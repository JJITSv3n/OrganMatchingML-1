# OrganMatch - ML-Powered Organ Donation Matching System

A comprehensive web-based platform that uses **Machine Learning (Random Forest)** to predict donor-recipient organ compatibility, helping hospitals and medical staff make informed decisions about organ transplants.

## Features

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

## Installation & Setup

### Development Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
# Development mode (debug enabled)
FLASK_DEBUG=true python app.py
```

3. Open your browser to `http://localhost:5000`

### Production Setup

⚠️ **IMPORTANT**: The default configuration is for development only!

For production deployment, see **[PRODUCTION_SETUP.md](PRODUCTION_SETUP.md)** for:
- Secure SECRET_KEY configuration
- Production WSGI server setup (Gunicorn)
- HTTPS configuration
- Database migration to PostgreSQL
- Security hardening
- Backup strategies

Quick production start:
```bash
# Set environment variables
export SESSION_SECRET="your-secure-random-key-here"
export FLASK_DEBUG=false

# Run with production server
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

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

## Project Structure

```
OrganMatch/
├── app.py                      # Main Flask application
├── models.py                   # Database models
├── requirements.txt            # Python dependencies
├── ml/
│   ├── feature_engineering.py  # Feature calculation
│   ├── train_model.py         # Model training
│   └── predict_model.py       # Prediction engine
├── data/
│   ├── donors_sample.csv      # Sample donor data
│   └── recipients_sample.csv  # Sample recipient data
├── templates/                  # HTML templates
│   ├── base.html
│   ├── dashboard.html
│   ├── add_donor.html
│   ├── add_recipient.html
│   ├── donors.html
│   ├── recipients.html
│   ├── matches.html
│   ├── upload.html
│   └── evaluate.html
├── models/                     # Trained ML models
└── uploads/                    # CSV upload storage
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
