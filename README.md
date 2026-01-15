# 🔐 Phishing Website Detection System

An AI-powered web application designed to detect phishing websites in real time by analyzing URL characteristics and security-related patterns. The system leverages machine learning to help users quickly identify potentially malicious websites and improve online safety.

## 🚀 Key Features
- Real-time phishing detection using machine learning  
- URL-based feature extraction for fast and lightweight analysis  
- Random Forest classifier for accurate predictions  
- Confidence score displayed with each prediction  
- Clean, professional web interface built with Flask  
- User-friendly alerts for phishing and legitimate websites  

## 🧠 How It Works
1. The user enters a website URL  
2. The system extracts security-relevant URL features  
3. A trained machine learning model classifies the website  
4. The result and confidence score are displayed instantly  

## 🛠️ Tech Stack
- **Python**
- **Flask**
- **Scikit-learn**
- **Pandas**
- **HTML & CSS**

## 📂 Project Structure
app/ # Flask web application and UI
  |- app.py
model/ # Model training scripts and saved ML model
  |- model_train.py
  |- phishing_url_model.pkl
datasets/ # Dataset used for training
  |- phishing.csv

## ▶️ Running the Application
```bash
pip install -r requirements.txt
cd model
python train_model.py
cd app
python app.py

🔮 Future Enhancements
-- HTML and behavioral feature extraction for advanced detection
-- Browser extension for automatic phishing alerts
-- Deep learning-based phishing classification
-- Cloud deployment for scalability