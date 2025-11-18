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
- **Machine Learning Engine**: A Random Forest Classifier (100 trees) predicts compatibility based on 11 engineered features, including HLA match score, blood compatibility, GPS distance, age difference, and medical risk scores. It handles missing data intelligently (dataset average for numeric, neutral default for categorical, skips GPS if missing).
- **Real-Time Location**: Secure API endpoints for updating donor/recipient GPS coordinates using the browser's geolocation API, enabling real-time distance calculations using `geopy`.
- **Automatic Model Retraining**: A background threading system automatically retrains the ML model upon data changes (individual additions or bulk uploads), ensuring non-blocking operations and using debouncing with smart queue management to prevent race conditions.
- **Interactive Dashboard**: Provides an overview of system statistics, organ distribution, and quick actions.
- **Compatibility Matching**: Displays color-coded compatibility scores, sortable and filterable by organ type.
- **Advanced Model Evaluation**: Comprehensive ML metrics including confusion matrix heatmap visualization, ROC curve with AUC score, classification report (precision, recall, F1-score), and feature importance analysis. Intelligently handles edge cases (no model, insufficient data) with partial metrics display and appropriate user guidance.
- **Model Configuration**: Settings page allowing customization of Random Forest parameters (n_estimators, max_depth, min_samples_split, min_samples_leaf) with validation and immediate retraining capability. Supports unlimited tree depth via checkbox UI.

### Feature Specifications
- **Login/Registration**: Secure authentication flows with protected redirects and session management.
- **Donor/Recipient Forms**: Comprehensive forms for capturing medical, genetic, and geographical data.
- **CSV Bulk Upload**: Facilitates large-scale data imports with template provision and validation.
- **Location Sharing**: One-click GPS updates and a dedicated page to view geodesic distances between all donor-recipient pairs, categorized by proximity.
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

## Deployment Notes
- **Database**: Uses PostgreSQL (DATABASE_URL) in production, SQLite fallback for development
- **Migration**: `migrate_to_postgres.py` script available to migrate existing SQLite data to PostgreSQL with full ID/timestamp preservation and foreign key integrity
- **Data Persistence**: All data (users, donors, recipients, matches, logs) persists across deployments via PostgreSQL