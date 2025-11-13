# QUICK START GUIDE

## 🚀 Get Started in 30 Seconds

### 1. Start Server
```bash
cd c:\Users\lenovo\shark_prediction
python run.py
```

### 2. Open Browser
```
http://localhost:5000
```

### 3. Make a Prediction
- Enter ocean parameters
- Click "Predict"
- See result!

---

## 📍 Two Main Pages

### 🔮 Prediction Page (/)
- Input 3 ocean parameters
- Get shark probability (0.0-1.0)
- See risk level with color indicator
- Visual probability bar

**Try these values:**
- Ocean Heat Content: `-200000000`
- Sea Level: `4`
- Ocean pH: `8`

### 🌍 Map Page (/map)
- 125K+ shark distribution points
- Click for details
- Color-coded by risk (Green=Low, Gold=Medium, Red=High)
- Interactive zoom and pan

---

## 📊 Sample Outputs

### Low Probability (0.0)
- Prediction: 0.0000
- Risk: 🟢 Low Risk
- Meaning: Minimal shark presence

### Medium Probability (0.5)
- Prediction: 0.5000
- Risk: 🟠 Medium Risk
- Meaning: Caution advised

### High Probability (1.0)
- Prediction: 1.0000
- Risk: 🔴 High Risk
- Meaning: Sharks likely present

---

## 🎨 Color Guide

### Predictions
- 🟢 Green: 0.0 - 0.33
- 🟠 Orange: 0.34 - 0.66
- 🔴 Red: 0.67 - 1.0

### Map Points
- 🟢 Green: Low probability
- 🟡 Gold: Medium probability
- 🔴 Orange-Red: High probability

---

## 🔧 If Something Goes Wrong

### Server won't start
```bash
pip install -r requirements.txt
python run.py
```

### Need to retrain model
```bash
python train_model.py
```

### Test predictions
```bash
python test_prediction.py
```

---

## 📞 Help

**Error in terminal?**
- Check logs carefully
- Try restarting server
- Check Python version (3.7+)

**Map not loading?**
- Refresh page
- Check internet connection
- Try different browser

**Predictions not working?**
- Check values are reasonable
- Ensure model file exists in `models/`
- Retrain model if needed

---

## 📚 See Also

- `LOGGING_REPORT.md` - Detailed logs and training info
- `TEMPLATE_IMPROVEMENTS.md` - UI/UX features
- `FINAL_STATUS.md` - Complete system status

---

**All ready!** 🎉 Enjoy using the Shark Prediction System!
