# 🫀 OrganMatch - AI-Powered Organ Donation Matching Platform

A sophisticated web-based organ donation matching system that uses **Machine Learning (Random Forest)** to predict donor-recipient compatibility. Built with Flask, PostgreSQL, and scikit-learn.

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Quick Start](#quick-start)
- [VS Code Setup](#vs-code-setup)
- [Running the Application](#running-the-application)
- [Deployment](#deployment)
- [Documentation](#-documentation)
- [Project Structure](#project-structure)
- [Contributing](#contributing)

---

## ✨ Features

- **Individual Registration Forms**: Add donors and recipients with detailed medical information
- **Bulk CSV Upload**: Import multiple donors/recipients at once via CSV files
- **ML Compatibility Prediction**: Random Forest model predicts compatibility percentage (0-100%)
- **Smart Missing Data Handling**: Automatically handles incomplete data with intelligent defaults
- **Interactive Dashboard**: Real-time statistics and visualizations
- **Best Match Recommendations**: View top compatible donors for each recipient
- **Model Evaluation**: Feature importance analysis and model metrics
- **Automatic Retraining**: Model updates when new data is added

## Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Machine Learning**: scikit-learn (Random Forest)
- **Data Processing**: pandas, numpy
- **Distance Calculation**: geopy
- **Frontend**: Bootstrap 5, Chart.js
- **Model Explainability**: SHAP

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- pip
- PostgreSQL (for production) or SQLite (for development)
- Git

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/organmatch.git
cd organmatch
```

2. **Create virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
# Copy example environment file
cp .env.example .env

# Generate secret key
python -c "import secrets; print(secrets.token_hex(32))"

# Edit .env and add your secret key
```

5. **Initialize database**
```bash
python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

6. **Run the application**
```bash
python app.py
```

7. **Access the application**
Open your browser to: `http://localhost:5000`

---

## 💻 VS Code Setup

### Recommended Extensions

Install recommended extensions by opening the Command Palette (`Ctrl+Shift+P`) and selecting "Extensions: Show Recommended Extensions".

The project includes pre-configured settings for:
- Python development
- Flask debugging
- Jinja templating
- SQLite viewing
- Code formatting (Black)

### Quick Start in VS Code

1. **Open the project**
```bash
code .
```

2. **Select Python Interpreter**
- Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on macOS)
- Type "Python: Select Interpreter"
- Choose the interpreter from your `venv` folder

3. **Run the application**
   - Press `F5` to start debugging
   - Or select "Flask: OrganMatch" from the Run menu

4. **Access the application**
   - Browser will open automatically to `http://localhost:5000`

### Debug Configuration

The project includes these debug configurations in `.vscode/launch.json`:
- **Flask: OrganMatch** - Run the web application with debugging
- **Python: Current File** - Run and debug any Python file
- **Python: Train Model** - Debug the ML model training

---

## 🏃 Running the Application

### Development Mode

```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Run application
python app.py
```

### Production Mode

#### Using Gunicorn (Linux/macOS)
```bash
gunicorn --config gunicorn.conf.py app:app
```

#### Using Docker
```bash
docker-compose up -d
```

See [docs/DEPLOYMENT_GUIDE.md](docs/DEPLOYMENT_GUIDE.md) for comprehensive deployment instructions.

---

## 🌐 Deployment

Quick deploy commands for popular platforms:

**Railway**
```bash
railway login
railway init
railway up
```

**Heroku**
```bash
heroku create organmatch-app
heroku addons:create heroku-postgresql:mini
git push heroku main
```

**Docker**
```bash
docker-compose up -d
```

**Replit (Recommended for Quick Deploy)**
- Already configured with Autoscale deployment
- Just click the "Deploy" button in the Replit interface
- Database and secrets automatically managed
- See [docs/DEPLOYMENT_GUIDE.md](docs/DEPLOYMENT_GUIDE.md) for details

📖 **Full deployment guide**: See [docs/DEPLOYMENT_GUIDE.md](docs/DEPLOYMENT_GUIDE.md) for detailed instructions on deploying to:
- Replit (easiest, recommended)
- Railway
- Heroku
- Render
- AWS EC2
- Digital Ocean
- Docker

---

## Features in Detail

### Individual Registration
- Add donors with: name, age, blood group, organ type, BMI, HLA typing, GPS location, storage hours, medical conditions
- Add recipients with: name, age, blood group, organ needed, BMI, HLA typing, GPS location, urgency level, medical conditions

### CSV Bulk Upload
Upload CSV files with the following columns:

**Donors CSV:**
```
name, age, blood_group, organ_type, bmi, hla_typing, latitude, longitude, 
organ_storage_hours, organ_size, diabetes, hypertension, smoking, alcohol
```

**Recipients CSV:**
```
name, age, blood_group, organ_needed, bmi, hla_typing, latitude, longitude, 
organ_size_needed, diabetes, hypertension, urgency_level
```

### ML Model Features
The Random Forest model uses these features for prediction:
- HLA Match Score (genetic compatibility)
- Blood Group Compatibility
- Organ Freshness Score
- GPS Distance (kilometers)
- Age Difference
- Organ Size Difference
- Donor & Recipient BMI
- Medical Risk Scores
- Urgency Level

### Missing Data Handling
The system automatically handles missing values with robust fallback logic:
- Numeric fields: Uses dataset median; if entire column is missing, defaults to 0
- Blood group/HLA: Uses neutral default values (0 or 0.5 score)
- GPS coordinates: Returns NaN for distance (handled gracefully)
- Medical conditions: Assumes no condition (0)
- **Critical**: All numeric features are guaranteed to have valid values before ML training/prediction, preventing crashes on incomplete datasets

## 📚 Documentation

Comprehensive documentation is available in the **[docs/](docs/)** folder:

- **[Quick Start Guide](docs/QUICK_START.md)** - Get running in 5 minutes
- **[VS Code Setup](docs/VSCODE_SETUP.md)** - Complete VS Code development setup
- **[Deployment Guide](docs/DEPLOYMENT_GUIDE.md)** - Deploy to production
- **[Developer Handover](docs/DEVELOPER_HANDOVER.md)** - Complete technical guide
- **[Feature Documentation](docs/VIEW_LOCATION_FEATURE.md)** - Location tracking features

See [docs/README.md](docs/README.md) for the complete documentation index.

---

## Project Structure

```
OrganMatch/
├── app.py                      # Main Flask application
├── models.py                   # Database models
├── config.py                   # Environment configuration
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
├── ml/                         # Machine learning modules
│   ├── feature_engineering.py  # Feature calculation
│   ├── train_model.py         # Model training
│   └── predict_model.py       # Prediction engine
├── data/                       # Sample datasets
│   ├── donors_sample.csv      # Sample donor data
│   └── recipients_sample.csv  # Sample recipient data
├── templates/                  # HTML Jinja templates
│   ├── base.html
│   ├── dashboard.html
│   ├── add_donor.html
│   ├── add_recipient.html
│   ├── donors.html
│   ├── recipients.html
│   ├── matches.html
│   ├── upload.html
│   └── evaluate.html
├── static/                     # Static assets
│   ├── css/
│   └── js/
├── models/                     # Trained ML models
├── uploads/                    # CSV upload storage
├── docs/                       # Comprehensive documentation
└── .vscode/                    # VS Code configuration
```

## API Endpoints

- `POST /api/predict` - Predict compatibility for specific donor-recipient pair
- `POST /api/retrain` - Retrain the ML model with current data

## Usage

1. **Add Data**: Use individual forms or CSV upload to add donors and recipients
2. **View Matches**: Navigate to Matches page to see all compatibility scores
3. **Analyze Model**: Check the Model Evaluation page for feature importance
4. **Retrain**: Click "Retrain Model" after adding significant new data

## Compatibility Scoring

- **80-100%**: Excellent Match (High compatibility)
- **50-79%**: Good Match (Moderate compatibility)
- **0-49%**: Poor Match (Low compatibility)

## Sample Data

The application comes with pre-loaded sample data (10 donors, 8 recipients) for immediate testing.

## License

This project is for educational and healthcare purposes.

---

**OrganMatch** - Saving Lives Through ML-Powered Organ Matching
