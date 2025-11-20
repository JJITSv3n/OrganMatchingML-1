# OrganMatch - AI-Powered Organ Donation Matching Platform

An intelligent, production-ready web application that uses Machine Learning to match organ donors with recipients, helping hospitals save lives through optimized compatibility prediction.

---

## 🎯 Project Overview

OrganMatch is a comprehensive organ donation matching system built with Flask, PostgreSQL, and scikit-learn. It leverages a Random Forest machine learning model to predict donor-recipient compatibility based on medical, genetic, and geographical factors, streamlining the organ matching process for healthcare providers.

---

## ✨ Key Improvements & Features

### 🤖 Machine Learning Engine
- **Random Forest Classifier** with 100 decision trees for accurate compatibility prediction
- **12 Engineered Features** including HLA match score, blood compatibility, organ freshness, GPS distance, age difference, medical risk scores, and more
- **Intelligent Missing Data Handling** - automatically manages incomplete data with smart defaults to prevent system crashes
- **Automatic Model Retraining** - background threading system that retrains the model when new data is added, with debouncing and queue management
- **Compatibility Scores** - generates 0-100% match percentages for every donor-recipient pair
- **Customizable ML Parameters** - adjust Random Forest hyperparameters (n_estimators, max_depth, min_samples_split, min_samples_leaf) through the Settings page

### 📊 Advanced Analytics & Visualization
- **Comprehensive Model Evaluation** with:
  - Confusion Matrix heatmap
  - ROC Curve with AUC score
  - Classification Report with precision, recall, and F1-score
  - Feature Importance Analysis
- **Interactive Dashboard** displaying:
  - Real-time system statistics
  - Organ distribution charts (Chart.js)
  - Recent activity feed
  - Quick action buttons
- **System Logs Page** - terminal-style interface with chronological, color-coded logs stored in database

### 🩺 Enhanced Compatibility Matching
The Matches page displays 12 detailed columns for comprehensive evaluation:
1. **Donor ID** - Unique identifier with blue badge
2. **Donor Name** - Full name with blood group and organ type
3. **Recipient ID** - Unique identifier with green badge
4. **Recipient Name** - Full name with blood group and organ needed
5. **Blood Compatibility** - Yes/No badge indicating ABO compatibility
6. **HLA Match Score** - Percentage match (0-100%) with color coding
7. **Storage Score** - Organ freshness based on storage hours (0-100)
8. **Urgency Level** - Recipient urgency on 1-10 scale with color-coded badges
9. **Donor Medical Conditions** - Diabetes, Hypertension, Smoking, Alcohol status
10. **Recipient Medical Conditions** - Diabetes, Hypertension status
11. **Distance** - GPS distance in kilometers
12. **Final Compatibility** - ML-predicted match percentage with visual indicators

### 🗺️ Real-Time Location Features
- **Interactive Map Selection** - Leaflet.js powered map interface for location selection
- **"Get Current Location"** button using browser geolocation API
- **"View Location"** feature that opens an interactive map modal with:
  - Embedded OpenStreetMap display
  - Link to open location in Google Maps
  - No browser permissions required (manual location setting available)
- **GPS Distance Calculation** - geodesic distance between donor-recipient pairs using geopy
- **Location Storage** - coordinates stored in database for persistent tracking

### 📁 Data Management
- **Individual Registration** - dedicated forms for donors and recipients with:
  - Medical information (Age, Gender, Blood Group, HLA Typing)
  - Health conditions (Diabetes, Hypertension, Smoking, Alcohol)
  - Organ details (Type, Size, Storage Hours, Urgency)
  - Geographic coordinates with map selection
- **Bulk CSV Upload** - import multiple records at once:
  - Template CSV files provided (`data/donors_sample.csv`, `data/recipients_sample.csv`)
  - Data validation with detailed error reporting
  - Automatic skipping of invalid rows
  - Summary page showing successful/failed imports
- **Data Export** - export donor and recipient data to CSV files
- **Required Field Validation** - ensures Age, Gender, Blood Group, HLA Typing, and Medical Conditions are provided

### 🔐 Security & Authentication
- **Secure User Authentication** with Flask-Login
- **Password Hashing** for secure credential storage
- **Session Management** with CSRF protection
- **Mandatory SESSION_SECRET** in production environment
- **Database Connection Pooling** for performance and security

### 🎨 Modern UI/UX Design
- **Purple Gradient Theme** (#667eea → #764ba2)
- **Glassmorphism Effects** for modern, elegant appearance
- **Professional Component Library** with consistent design patterns
- **Segoe UI Typography** with Font Awesome icons
- **Fully Responsive** design optimized for desktop, tablet, and mobile
- **Bootstrap 5** integration for reliable UI components
- **Interactive Elements** with smooth animations and transitions

### 🏗️ Production-Ready Architecture
- **Environment-based Configuration** (`config.py`) with Development, Production, and Testing modes
- **PostgreSQL Support** for production (Replit's built-in service)
- **SQLite Fallback** for local development
- **Database Schema** with dedicated tables:
  - Users (authentication)
  - Donors (donor information)
  - Recipients (recipient information)
  - MatchHistory (historical match records)
  - SystemLog (system events and debugging)
- **Clear Separation of Concerns** with organized project structure:
  - `/ml` - Machine learning modules
  - `/models` - Trained models and configurations
  - `/templates` - HTML templates
  - `/static` - CSS, JavaScript, images
  - `/data` - Sample CSV files

### 🛠️ Development Tools
- **VS Code Integration** with pre-configured settings:
  - `setup_vscode.sh` and `setup_vscode.bat` scripts
  - `run.sh` and `run.bat` for easy startup
  - Debugging configurations
  - Detailed setup documentation (`VSCODE_SETUP.md`, `VSCODE_QUICK_START.md`)
- **System Logging** with database persistence for debugging
- **Error Handling** with graceful fallbacks throughout the application

### 🚀 Deployment Support
- **Multi-Platform Deployment** guides for:
  - Heroku
  - Railway
  - Docker
  - AWS
  - Other cloud platforms
- **Production Checklists** for safe deployment
- **Environment Variables** management
- **Database Migration** support

---

## 🧬 ML Feature Engineering

The system calculates 12 medically-relevant features for compatibility prediction:

1. **HLA Match Score** - Genetic compatibility based on Human Leukocyte Antigen matching
2. **Blood Group Compatibility** - ABO blood type compatibility matrix
3. **Organ Freshness Score** - Time-based viability calculation:
   - Kidney: 36 hours max
   - Liver: 12 hours max
   - Heart: 6 hours max
   - Lung: 8 hours max
   - Intestine: 6 hours max
   - Formula: `(1 - storage_hours / max_hours) × 100`
4. **GPS Distance** - Geodesic distance between donor and recipient locations
5. **Age Difference** - Absolute age gap between donor and recipient
6. **Organ Size Difference** - Size matching for optimal fit
7. **Donor BMI** - Body Mass Index of donor
8. **Recipient BMI** - Body Mass Index of recipient
9. **Donor Medical Risk** - Composite score from Diabetes, Hypertension, Smoking, Alcohol
10. **Recipient Medical Risk** - Composite score from Diabetes and Hypertension
11. **Gender Compatibility** - Weighted scoring for size matching considerations
12. **Urgency Level** - Recipient's need urgency (1-10 scale)

---

## 📦 Technology Stack

### Backend
- **Flask 3.0.0** - Web framework
- **Flask-Login 0.6.3** - User session management
- **SQLAlchemy** - Database ORM
- **psycopg2-binary** - PostgreSQL adapter
- **scikit-learn 1.3.2** - Machine learning library
- **pandas 2.1.3** - Data processing
- **numpy 1.26.2** - Numerical operations
- **geopy 2.4.1** - Geodesic distance calculations

### Frontend
- **Bootstrap 5** - UI framework
- **Chart.js** - Data visualization
- **Leaflet.js 1.9.4** - Interactive maps
- **Font Awesome** - Icon library
- **Custom CSS** - Glassmorphism theme

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- PostgreSQL (for production) or SQLite (for development)

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd organmatch
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
export SESSION_SECRET=your-secret-key-here
export DATABASE_URL=postgresql://user:password@localhost/organmatch  # Optional
```

4. **Initialize the database**
```bash
python app.py
# The database will be created automatically
```

5. **Run the application**
```bash
python app.py
# Or use the provided scripts:
./run.sh  # Linux/Mac
run.bat   # Windows
```

6. **Access the application**
```
Open your browser and navigate to: http://localhost:5000
```

---

## 📖 Usage Guide

### 1. User Registration & Login
- Create an account on the registration page
- Log in with your credentials

### 2. Adding Donors
- Navigate to "Add Donor" page
- Fill in required fields: Name, Age, Gender, Blood Group, HLA Typing, Medical Conditions
- Optionally add location using the interactive map or "Get Current Location" button
- Submit the form

### 3. Adding Recipients
- Navigate to "Add Recipient" page
- Fill in required fields: Name, Age, Gender, Blood Group, HLA Typing, Medical Conditions, Organ Needed
- Set urgency level (1-10)
- Optionally add location
- Submit the form

### 4. Bulk Upload via CSV
- Navigate to "Bulk Upload" page
- Download the sample CSV templates
- Fill in your data following the template format
- Upload the CSV file
- Review the upload summary

### 5. Viewing Matches
- Navigate to "Matches" page
- View comprehensive compatibility scores for all donor-recipient pairs
- Sort by compatibility percentage to find best matches
- Review detailed information including HLA match, blood compatibility, distance, and medical conditions

### 6. Evaluating Model Performance
- Navigate to "Evaluate" page
- View confusion matrix, ROC curve, and feature importance
- Analyze model accuracy and performance metrics

### 7. Customizing ML Parameters
- Navigate to "Settings" page
- Adjust Random Forest parameters:
  - Number of trees (n_estimators)
  - Maximum depth (max_depth)
  - Minimum samples for split (min_samples_split)
  - Minimum samples per leaf (min_samples_leaf)
- Click "Update & Retrain" to apply changes

### 8. Viewing System Logs
- Navigate to "Logs" page
- Filter logs by category (All, Training, Upload, Error)
- Monitor system events and debug issues

---

## 🔄 Automatic Model Retraining

The system automatically retrains the ML model when:
- New donors are added (individually or via CSV)
- New recipients are added (individually or via CSV)
- ML parameters are updated in Settings

**Features:**
- Background threading prevents UI blocking
- Debouncing mechanism (3-second delay) prevents excessive retraining
- Smart queue management handles rapid data additions
- Real-time status updates displayed to users
- All training events logged to database

---

## 📊 Database Schema

### Users Table
- id, username, email, password_hash, created_at

### Donors Table
- id, name, age, gender, blood_group, hla_typing, organ_type, organ_size, organ_storage_hours
- diabetes, hypertension, smoking, alcohol, bmi
- latitude, longitude, created_at

### Recipients Table
- id, name, age, gender, blood_group, hla_typing, organ_needed, organ_size_needed, urgency_level
- diabetes, hypertension, bmi
- latitude, longitude, created_at

### SystemLog Table
- id, timestamp, level, message, category

### MatchHistory Table
- id, donor_id, recipient_id, compatibility_score, timestamp

---

## 🎯 Future Enhancements

Potential improvements for future versions:
- Real-time notifications for new high-compatibility matches
- Multi-organ matching support
- Historical match tracking and analytics
- API endpoints for third-party integrations
- Mobile app development
- Advanced filtering and search capabilities
- Export matches to PDF reports
- Integration with hospital management systems

---

## 📝 License

This project is intended for educational and healthcare purposes. Please ensure compliance with local healthcare regulations and data protection laws when deploying.

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

---

## 📧 Support

For questions, issues, or feature requests, please open an issue on the project repository.

---

## 🙏 Acknowledgments

- Medical compatibility algorithms based on established transplant medicine guidelines
- UI design inspired by modern healthcare applications
- Built with support from the Flask, scikit-learn, and Bootstrap communities

---

**OrganMatch** - Saving lives through intelligent organ matching technology 💚
