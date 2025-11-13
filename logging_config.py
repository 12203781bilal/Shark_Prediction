"""
Centralized Logging Configuration
Tracks all activities: training, predictions, errors, and changes
"""

import logging
import os
from datetime import datetime
import json

# Create logs directory if it doesn't exist
LOGS_DIR = os.path.join(os.path.dirname(__file__), "logs")
os.makedirs(LOGS_DIR, exist_ok=True)

# Unified events log (JSON lines) and legacy log paths
EVENTS_LOG = os.path.join(LOGS_DIR, "events.log")
# Legacy files (we keep them for migration/backwards compatibility)
TRAINING_LOG = os.path.join(LOGS_DIR, "training.log")
PREDICTION_LOG = os.path.join(LOGS_DIR, "predictions.log")
ERROR_LOG = os.path.join(LOGS_DIR, "errors.log")
ACTIVITY_LOG = os.path.join(LOGS_DIR, "activity.log")
CHANGES_LOG = os.path.join(LOGS_DIR, "changes.json")

# Create formatters
DETAILED_FORMATTER = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

SIMPLE_FORMATTER = logging.Formatter(
    '%(levelname)s: %(message)s'
)

def setup_logger(name, log_file, level=logging.INFO):
    """Setup individual logger for different purposes (legacy support).
    The application will prefer writing structured JSON events to EVENTS_LOG.
    This helper is retained for compatibility with older modules that call
    into module-level loggers directly.
    """
    # If no log_file provided (or None), return a logger with a NullHandler
    logger = logging.getLogger(name)
    logger.setLevel(level)
    # If a real file path is provided, add a FileHandler; otherwise keep it silent
    if log_file:
        # Avoid adding duplicate handlers on repeated imports
        if not any(isinstance(h, logging.FileHandler) and getattr(h, 'baseFilename', None) == os.path.abspath(log_file)
                   for h in logger.handlers):
            handler = logging.FileHandler(log_file)
            handler.setFormatter(DETAILED_FORMATTER)
            logger.addHandler(handler)
    else:
        # Ensure logger has a NullHandler to avoid 'No handler' warnings
        if not any(isinstance(h, logging.NullHandler) for h in logger.handlers):
            logger.addHandler(logging.NullHandler())

    return logger

# Legacy specialized loggers are not created to avoid producing multiple files.
# Existing legacy files will be migrated into EVENTS_LOG by migrate_legacy_logs().
training_logger = setup_logger('TRAINING', None)
prediction_logger = setup_logger('PREDICTION', None)
error_logger = setup_logger('ERROR', None, logging.ERROR)
activity_logger = setup_logger('ACTIVITY', None)

def _write_event(event_type, payload):
    """Write a structured event to the unified EVENTS_LOG as a JSON line.
    payload should be a dict. This function will add 'event_type' and
    'timestamp' fields automatically.
    """
    timestamp = datetime.utcnow().isoformat() + 'Z'
    event = {
        'timestamp': timestamp,
        'event_type': event_type,
        'payload': payload
    }
    try:
        with open(EVENTS_LOG, 'a', encoding='utf-8') as f:
            f.write(json.dumps(event) + '\n')
    except Exception as e:
        # Fall back to printing; do not crash the app for logging failures
        print(f"Failed to write to events log: {e}")

    # NOTE: legacy per-purpose log files are deprecated. All events are
    # written to EVENTS_LOG (JSON lines). Legacy files are migrated then
    # removed by `migrate_legacy_logs()` to keep a single source-of-truth.


def log_training_event(event_type, data):
    """Log training events with structured data to unified events log."""
    _write_event('TRAINING', {'event': event_type, 'data': data})
    print(f"[TRAINING] {event_type}: {data}")

def log_prediction_event(inputs, output, confidence=None):
    """Log prediction events to unified events log."""
    payload = {
        'inputs': inputs,
        'output': output,
        'confidence': confidence
    }
    _write_event('PREDICTION', payload)

def log_error_event(error_type, error_message, context=None):
    """Log errors to unified events log."""
    payload = {
        'error_type': error_type,
        'error_message': str(error_message),
        'context': context
    }
    _write_event('ERROR', payload)
    print(f"[ERROR] {error_type}: {error_message}")

def log_activity(action, details):
    """Log general activity to unified events log."""
    payload = {'action': action, 'details': details}
    _write_event('ACTIVITY', payload)
    print(f"[ACTIVITY] {action}: {details}")

def log_change(change_type, file_path, description, before=None, after=None):
    """Log code/data changes"""
    timestamp = datetime.utcnow().isoformat() + 'Z'
    change_record = {
        'timestamp': timestamp,
        'change_type': change_type,
        'file': file_path,
        'description': description,
        'before': before,
        'after': after
    }
    # Write change event to unified events log. We do NOT maintain a
    # separate changes.json file anymore.
    try:
        _write_event('CHANGE', change_record)
        print(f"[CHANGE] {change_type} in {file_path}: {description}")
    except Exception as e:
        print(f"Error logging change: {str(e)}")

def get_logs_summary():
    """Get summary of all logs"""
    summary = {
        'timestamp': datetime.utcnow().isoformat() + 'Z',
        'events_log_exists': os.path.exists(EVENTS_LOG),
        'changes_log_exists': os.path.exists(CHANGES_LOG),
        'files': {
            'events_log': EVENTS_LOG,
            'changes_log': CHANGES_LOG
        }
    }
    return summary


def migrate_legacy_logs():
    """Combine existing legacy logs into the unified events log.
    This is safe to run multiple times; it will skip duplicates by checking
    for an existing identical line.
    """
    migrated = 0
    existing_lines = set()
    if os.path.exists(EVENTS_LOG):
        try:
            with open(EVENTS_LOG, 'r', encoding='utf-8') as f:
                for line in f:
                    existing_lines.add(line.strip())
        except Exception:
            existing_lines = set()

    # Helper to append if not present
    def append_event(event_type, payload):
        nonlocal migrated
        ev = json.dumps({'timestamp': datetime.utcnow().isoformat() + 'Z', 'event_type': event_type, 'payload': payload})
        if ev not in existing_lines:
            with open(EVENTS_LOG, 'a', encoding='utf-8') as f:
                f.write(ev + '\n')
            migrated += 1

    # Migrate predictions/training/activity/errors as best-effort
    # Training/prediction/activity/error are plain text json lines in legacy files
    legacy_files = [TRAINING_LOG, PREDICTION_LOG, ACTIVITY_LOG, ERROR_LOG]
    for file in legacy_files:
        if os.path.exists(file):
            try:
                with open(file, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        line = line.strip()
                        if not line:
                            continue
                        # Try to load JSON from the message portion
                        try:
                            # legacy lines may have prefixes like 'INFO - [DATA_LOADING] {json}'
                            idx = line.find('{')
                            if idx != -1:
                                payload = json.loads(line[idx:])
                            else:
                                payload = {'message': line}
                        except Exception:
                            payload = {'message': line}
                        # Derive event type from filename
                        if 'training' in os.path.basename(file):
                            et = 'TRAINING'
                        elif 'prediction' in os.path.basename(file):
                            et = 'PREDICTION'
                        elif 'activity' in os.path.basename(file):
                            et = 'ACTIVITY'
                        elif 'error' in os.path.basename(file):
                            et = 'ERROR'
                        else:
                            et = 'LOG'
                        append_event(et, payload)
            except Exception:
                continue

    # Migrate changes.json (list)
    if os.path.exists(CHANGES_LOG):
        try:
            with open(CHANGES_LOG, 'r', encoding='utf-8') as f:
                changes = json.load(f)
            if isinstance(changes, list):
                for c in changes:
                    append_event('CHANGE', c)
        except Exception:
            pass

    # After successful migration, remove legacy files to enforce single-log policy
    legacy_to_remove = [TRAINING_LOG, PREDICTION_LOG, ACTIVITY_LOG, ERROR_LOG, CHANGES_LOG]
    for lf in legacy_to_remove:
        try:
            if os.path.exists(lf):
                os.remove(lf)
        except Exception:
            # ignore removal errors
            pass

    return migrated


# Run migration at import time to consolidate old logs into the unified events log.
# This keeps a single source-of-truth file `logs/events.log` and removes legacy files.
try:
    migrated_count = migrate_legacy_logs()
    if migrated_count:
        print(f"Migrated {migrated_count} legacy log entries into: {EVENTS_LOG}")
except Exception as _:
    # Don't break the application if migration fails; it's best-effort
    pass

if __name__ == "__main__":
    # Test logging
    print("Testing Logging System...")
    print("=" * 60)
    
    log_activity("System Startup", "Logging system initialized")
    log_training_event("INITIALIZATION", {"status": "ready", "model": "RandomForest"})
    log_prediction_event(
        {"ocean_heat": -200000000, "sea_level": 4, "ocean_ph": 8},
        0.42,
        0.95
    )
    log_error_event("WARNING", "This is a test error message", {"context": "testing"})
    log_change("CODE_MODIFICATION", "app/model.py", "Added logging to predictions")
    
    print("\n" + "=" * 60)
    print("Logging Test Complete!")
    print("\nLog Files Created:")
    summary = get_logs_summary()
    for key, value in summary['files'].items():
        if os.path.exists(value):
            file_size = os.path.getsize(value)
            print(f"  ✓ {key}: {file_size} bytes")
