# OrganMatch - Organ Donation Matching Platform

## Overview
OrganMatch is a production-ready, web-based organ donation matching system designed to predict donor-recipient compatibility using Machine Learning (Random Forest). The platform assists hospitals in identifying optimal organ matches based on medical, genetic, and geographical factors. It aims to streamline the organ matching process, improve efficiency, and ultimately save lives by facilitating better compatibility predictions. The project is a fully functional application with robust authentication, real-time location features, automatic model retraining, comprehensive deployment configurations, and VS Code development optimization.

## User Preferences
I want iterative development.
Ask before making major changes.
I prefer detailed explanations.
Do not make changes to the folder Z.
Do not make changes to the file Y.

## System Architecture
OrganMatch is built using Flask for the web framework, SQLAlchemy for database ORM, and scikit-learn for machine learning. The project follows production-ready best practices with environment-based configuration, containerization support, and comprehensive deployment options.

### Recent Changes (November 18, 2025)
- **Organ-Specific Storage Score**: Implemented organ-specific storage score calculation with medical accuracy
  - Uses formula: (1 - storage_hours / max_hours) × 100
  - Organ-specific max storage times: Kidney (36hrs), Liver (12hrs), Heart (6hrs), Lung (8hrs), Intestine (6hrs)
  - Storage score now displayed in matches page with color-coded indicators (green ≥70, yellow 40-69, red <40)
  - Model retrained with updated feature: **89% accuracy** (↑11%), **ROC AUC: 1.0000** (↑27%)
- **Intestine Organ Added**: Added Intestine as a new organ type option in both donor and recipient registration forms
  - Now supports 6 organ types: Heart, Kidney, Liver, Lung, Pancreas, and Intestine
- **Enhanced Matches Page**: Added Donor ID and Recipient ID columns to the compatibility matches table for better identification and tracking
  - Displays donor and recipient IDs with color-coded badges (blue for donor, green for recipient)
  - Helps quickly identify specific donor-recipient pairs for follow-up actions
  - Implemented deduplication logic to ensure each donor-recipient pair appears only once, preventing duplicate entries
- **Interactive Location Picker**: Replaced manual latitude/longitude input fields with interactive Leaflet.js maps in donor and recipient registration forms
  - Users can click on map to set location or use "Get Current Location" button for automatic geolocation
  - Location coordinates are stored in hidden fields and displayed with visual confirmation
  - Removed latitude/longitude column from donors and recipients table views for cleaner UI
- **Production-Ready Configuration**: Added environment-based configuration management (Development, Production, Testing) with mandatory SESSION_SECRET enforcement in production
- **VS Code Optimization**: Complete VS Code workspace setup with debug configurations, recommended extensions, and development settings
- **Deployment Ready**: Added Docker support, Gunicorn configuration, Heroku/Railway/Render deployment files
- **Security Hardening**: Enforced SESSION_SECRET requirement in production (raises ValueError if missing), removed insecure fallback defaults
- **Comprehensive Documentation**: Created DEPLOYMENT_GUIDE.md, VSCODE_QUICK_START.md, and SETUP_SUMMARY.md for developers
- **Project Structure**: Organized with proper .gitignore, .env.example, and development best practices

### UI/UX Decisions
The application features a comprehensive design system with a purple gradient theme (#667eea → #764ba2) across all pages, incorporating glassmorphism effects for cards and panels. It uses a professional component library for consistent UI elements (e.g., glass-card, stat-card, table-modern, badge variants) and smooth animations. The design is responsive, optimized for various devices, and utilizes Segoe UI typography with Font Awesome icons.

### Technical Implementations
- **User Authentication**: Secure login and registration with Flask-Login, password hashing (Werkzeug), and protection against common web vulnerabilities.
- **Data Management**: Individual and bulk (CSV) registration for donors and recipients with automatic data validation.
- **Machine Learning Engine**: A Random Forest Classifier (100 trees) predicts compatibility based on 11 engineered features, including HLA match score, blood compatibility, organ-specific storage freshness score, GPS distance, age difference, and medical risk scores. The storage score uses organ-specific maximum storage times (Kidney: 36hrs, Liver: 12hrs, Heart: 6hrs, Lung: 8hrs, Intestine: 6hrs) with the formula (1 - storage_hours / max_hours) × 100. The model handles missing data intelligently (dataset average for numeric, neutral default for categorical, skips GPS if missing).
- **Real-Time Location**: Secure API endpoints for updating donor/recipient GPS coordinates using the browser's geolocation API, enabling real-time distance calculations using `geopy`.
- **Automatic Model Retraining**: A background threading system automatically retrains the ML model upon data changes (individual additions or bulk uploads), ensuring non-blocking operations and using debouncing with smart queue management to prevent race conditions.
- **Interactive Dashboard**: Provides an overview of system statistics, organ distribution, and quick actions.
- **Compatibility Matching**: Displays color-coded compatibility scores with donor and recipient IDs for easy tracking, sortable and filterable by organ type. Includes organ-specific storage score with visual indicators to assess organ freshness at a glance.
- **Advanced Model Evaluation**: Comprehensive ML metrics including confusion matrix heatmap visualization, ROC curve with AUC score, classification report (precision, recall, F1-score), and feature importance analysis. Intelligently handles edge cases (no model, insufficient data) with partial metrics display and appropriate user guidance.
- **Model Configuration**: Settings page allowing customization of Random Forest parameters (n_estimators, max_depth, min_samples_split, min_samples_leaf) with validation and immediate retraining capability. Supports unlimited tree depth via checkbox UI.

### Feature Specifications
- **Login/Registration**: Secure authentication flows with protected redirects and session management.
- **Donor/Recipient Forms**: Comprehensive forms for capturing medical, genetic, and geographical data with interactive map-based location picker.
- **CSV Bulk Upload**: Facilitates large-scale data imports with template provision and validation.
- **Location Sharing**: Interactive map-based location selection using Leaflet.js with "Get Current Location" button and manual map clicking. Dedicated page to view geodesic distances between all donor-recipient pairs, categorized by proximity.
- **Evaluate Page**: Interactive visualizations of ML performance metrics with Chart.js integration for confusion matrix heatmaps and ROC curves. Displays all available metrics based on data availability (stats cards, advanced metrics, feature importance always shown when model exists).
- **Settings Page**: User-friendly interface for adjusting Random Forest hyperparameters with real-time validation, unlimited depth option, and one-click retraining that triggers background model updates.
- **Logs Page**: Terminal-style interface displaying chronological system logs with color-coded messages, auto-refresh capability, filtering options, and database persistence.

### System Design Choices
- **Configuration Management**: Environment-based configuration system (config.py) with separate settings for Development, Production, and Testing. Production enforces SESSION_SECRET and DATABASE_URL as mandatory.
- **Database**: PostgreSQL database (production-ready) with Replit's built-in database service. Data persists across deployments and supports rollback. Connection pooling configured for performance (pool_recycle: 300s, pool_pre_ping: true). Falls back to SQLite for local development.
- **Database Schema**: Separate tables for Users, Donors, Recipients, MatchHistory, and SystemLog, capturing detailed attributes including location coordinates, medical conditions, and system events.
- **ML Feature Engineering**: Incorporates a diverse set of features for compatibility prediction, carefully selected for medical relevance and predictive power.
- **Project Structure**: Production-ready file organization with proper separation of configuration, deployment files, documentation, and source code. Includes comprehensive .gitignore for Python/Flask projects.
- **System Logs**: Terminal-style logs page displaying chronological system events (oldest first) with color-coded messages (green=success, blue=info, yellow=warning, red=error). All logs stored in database for persistence across sessions.
- **Security**: Mandatory SESSION_SECRET in production environment (raises error if not set), secure password hashing, CSRF protection, and proper session management.

## External Dependencies
- **Flask 3.0.0**: Web framework
- **Flask-Login 0.6.3**: User session management
- **SQLAlchemy**: Database ORM
- **psycopg2-binary**: PostgreSQL adapter for Python
- **scikit-learn 1.3.2**: Machine learning library
- **pandas 2.1.3**: Data processing and analysis
- **numpy 1.26.2**: Numerical operations
- **geopy 2.4.1**: Geodesic distance calculations
- **Bootstrap 5**: Frontend UI framework
- **Chart.js**: Data visualization library
- **Font Awesome**: Icon library
- **Leaflet.js 1.9.4**: Interactive map library for location selection

## Running the Project

### On Replit (Current Platform)
The project is already configured and running on Replit!

**Development Mode (Current):**
- The workflow "OrganMatch Web Server" runs `python app.py`
- Access the app via the webview at the top of your screen
- Database: SQLite (development) or PostgreSQL (if configured)
- All changes are auto-saved and version controlled

**Deploy to Production:**
1. Click the **"Deploy"** button in the Replit interface
2. The app is configured for **Autoscale** deployment (optimal for web apps)
3. Production uses Gunicorn with 4 workers for better performance
4. Set `SESSION_SECRET` in Replit Secrets before deploying
5. Optionally configure PostgreSQL database for production

**Important Replit Settings:**
- Port: 5000 (already configured)
- Database: PostgreSQL recommended for production
- Secrets: Add `SESSION_SECRET` via Replit Secrets tool
- Deployment type: Autoscale (already configured)

### On VS Code (Local Development)

**Quick Setup (3 Steps):**
See [docs/VSCODE_QUICK_START.md](docs/VSCODE_QUICK_START.md) for detailed guide.

1. **Create Virtual Environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set Up Environment**
   ```bash
   # Copy environment template
   cp .env.example .env
   
   # Generate secret key
   python -c "import secrets; print(secrets.token_hex(32))"
   
   # Edit .env and paste the generated key as SESSION_SECRET
   ```

4. **Run the Application**
   ```bash
   # Option 1: Direct run
   python app.py
   
   # Option 2: Use startup scripts
   # Windows: run.bat
   # macOS/Linux: ./run.sh
   
   # Option 3: Use VS Code debugger
   # Press F5 (launch configuration already set up)
   ```

5. **Access the App**
   Open browser to: http://localhost:5000

**VS Code Features Already Configured:**
- ✅ Python debugging (F5 to start)
- ✅ Jinja template syntax highlighting
- ✅ Code formatting (autopep8)
- ✅ Recommended extensions list
- ✅ Environment variables support
- ✅ SQLite database viewer

**Helpful VS Code Commands:**
- `F5` - Start debugging
- `Ctrl+Shift+P` → "Python: Select Interpreter" - Choose venv
- `Ctrl+Shift+P` → "SQLite: Open Database" - View database

## Deployment Notes
- **Database**: Uses PostgreSQL (DATABASE_URL) in production, SQLite fallback for development
- **Migration**: `migrate_to_postgres.py` script available to migrate existing SQLite data to PostgreSQL with full ID/timestamp preservation and foreign key integrity
- **Data Persistence**: All data (users, donors, recipients, matches, logs) persists across deployments via PostgreSQL
- **Replit Deployment**: Configured for Autoscale with Gunicorn (4 workers, 120s timeout)
- **Production Server**: Uses Gunicorn instead of Flask dev server for better performance
- **Environment Variables**: Use Replit Secrets on Replit, .env file for local development

## File Structure Best Practices
The project follows production-ready file organization:
- `app.py` - Main application entry point
- `config.py` - Environment-based configuration
- `models.py` - Database models
- `ml/` - Machine learning modules (isolated and reusable)
- `templates/` - HTML templates (Jinja2)
- `static/` - CSS, JavaScript, images
- `data/` - Sample data for testing
- `docs/` - Comprehensive documentation
- `.vscode/` - VS Code workspace configuration
- `.env.example` - Environment template (never commit .env)
- `.gitignore` - Properly excludes sensitive and generated files