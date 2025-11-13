"""
Log Viewer - View all logs in a user-friendly format
Shows: Training logs, Predictions, Errors, Activity, and Changes
"""

import os
import json
from datetime import datetime
from pathlib import Path

LOGS_DIR = os.path.join(os.path.dirname(__file__), "logs")
EVENTS_LOG = os.path.join(LOGS_DIR, 'events.log')

def print_header(title):
    """Print formatted header"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80)

def view_log_file(file_path, max_lines=50):
    """View contents of a log file"""
    if not os.path.exists(file_path):
        print(f"❌ Log file not found: {file_path}")
        return
    
    file_size = os.path.getsize(file_path)
    print(f"📄 File: {os.path.basename(file_path)} ({file_size} bytes)")
    print("-" * 80)
    
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
        
        # Show last N lines if file is large
        if len(lines) > max_lines:
            print(f"⚠️  Showing last {max_lines} of {len(lines)} lines:\n")
            display_lines = lines[-max_lines:]
        else:
            display_lines = lines
        
        for line in display_lines:
            print(line.rstrip())
        
        if len(lines) > max_lines:
            print(f"\n... and {len(lines) - max_lines} more lines")
    
    except Exception as e:
        print(f"Error reading file: {str(e)}")

def view_json_log(file_path, max_items=20):
    """View JSON log file (changes log)"""
    if not os.path.exists(file_path):
        print(f"❌ Log file not found: {file_path}")
        return
    
    file_size = os.path.getsize(file_path)
    print(f"📄 File: {os.path.basename(file_path)} ({file_size} bytes)")
    print("-" * 80)
    
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
        
        if isinstance(data, list):
            if len(data) > max_items:
                print(f"⚠️  Showing last {max_items} of {len(data)} changes:\n")
                display_data = data[-max_items:]
            else:
                display_data = data
            
            for i, item in enumerate(display_data, 1):
                print(f"\n[{i}] {json.dumps(item, indent=2)}")
            
            if len(data) > max_items:
                print(f"\n... and {len(data) - max_items} more changes")
        else:
            print(json.dumps(data, indent=2))
    
    except Exception as e:
        print(f"Error reading JSON file: {str(e)}")


def get_logs_summary():
    """Get summary of all logs"""
    print_header("📊 LOGS SUMMARY")
    
    if not os.path.exists(LOGS_DIR):
        print("❌ Logs directory not found!")
        return
    # Show only the unified events log (single source-of-truth)
    total_size = 0
    if os.path.exists(EVENTS_LOG):
        size = os.path.getsize(EVENTS_LOG)
        total_size += size
        try:
            lines = sum(1 for _ in open(EVENTS_LOG, 'r', encoding='utf-8', errors='ignore'))
        except Exception:
            lines = 0
        status = "✅" if size > 0 else "⚠️"
        print(f"{status} {'Unified Events Log':20} - {'events.log':20} ({size:>8} bytes, {lines} lines)")
    else:
        print(f"❌ {'Unified Events Log':20} - {'events.log':20} (NOT FOUND)")

    print(f"\n📦 Total logs size: {total_size} bytes")
    print(f"📁 Logs directory: {LOGS_DIR}")

def view_all_logs():
    """View all logs"""
    
    if not os.path.exists(LOGS_DIR):
        print("❌ Logs directory not found!")
        return
    
    # Summary
    get_logs_summary()

    # Unified events log
    print_header("📚 UNIFIED EVENTS LOG (last 200 lines)")
    if os.path.exists(EVENTS_LOG):
        try:
            with open(EVENTS_LOG, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
            display = lines[-200:] if len(lines) > 200 else lines
            for ln in display:
                try:
                    ev = json.loads(ln)
                    print(json.dumps(ev, indent=2))
                except Exception:
                    print(ln.strip())
        except Exception as e:
            print(f"Error reading events log: {e}")
    else:
        print("No unified events log found.")
    print("\n" + "=" * 80)
    print("✅ Log viewing complete!")
    print("=" * 80)

def view_specific_log(log_type):
    """View specific log type"""
    
    if not os.path.exists(LOGS_DIR):
        print("❌ Logs directory not found!")
        return
    
    lt = log_type.lower()
    if lt in ('events', 'all'):
        print_header('📊 UNIFIED EVENTS')
        if os.path.exists(EVENTS_LOG):
            view_all_logs()
        else:
            print('No events.log found.')
        return

    print(f"❌ Unknown or deprecated log type: {log_type}. Try 'events' or 'summary'.")

def clean_logs():
    """Clear all logs"""
    if not os.path.exists(LOGS_DIR):
        print("❌ Logs directory not found!")
        return
    
    print("⚠️  Are you sure you want to clear all logs? (yes/no): ", end="")
    response = input().strip().lower()
    
    if response == 'yes':
        for file in os.listdir(LOGS_DIR):
            file_path = os.path.join(LOGS_DIR, file)
            try:
                if os.path.isfile(file_path):
                    os.remove(file_path)
                    print(f"✅ Deleted: {file}")
            except Exception as e:
                print(f"❌ Error deleting {file}: {str(e)}")
        print("\n✅ All logs cleared!")
    else:
        print("❌ Operation cancelled")

if __name__ == "__main__":
    import sys
    
    print("\n" + "=" * 80)
    print("  🦈 SHARK PREDICTION SYSTEM - LOG VIEWER")
    print("=" * 80)
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == 'summary':
            get_logs_summary()
        elif command == 'all' or command == 'events':
            view_all_logs()
        elif command == 'clean':
            clean_logs()
        else:
            print(f"❌ Unknown command: {command}")
            print("\nUsage: python view_logs.py [command]")
            print("\nCommands:")
            print("  summary      - Show logs summary")
            print("  all/events   - View the unified events log")
            print("  clean        - Clear all logs")
    else:
        # Default: show summary
        get_logs_summary()
        print("\n💡 Usage: python view_logs.py [command]")
        print("   Example: python view_logs.py all")
