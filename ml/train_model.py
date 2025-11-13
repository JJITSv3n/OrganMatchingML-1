import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
import joblib
import os
import warnings
from ml.feature_engineering import create_features
warnings.filterwarnings('ignore')

def train_model(donors_df, recipients_df, model_path='models/random_forest.joblib'):
    print("🔧 Creating features from donor-recipient pairs...")
    
    X_df, y = create_features(donors_df, recipients_df)
    
    if len(X_df) == 0:
        print("⚠️ No valid donor-recipient pairs found. Cannot train model.")
        return None
    
    if len(X_df) < 5:
        print(f"⚠️ Only {len(X_df)} samples available. Need at least 5 for proper training.")
        print("   Using all data for training (no test split).")
    
    feature_columns = [col for col in X_df.columns if col not in ['donor_id', 'recipient_id']]
    
    X = X_df[feature_columns].copy()
    for col in X.columns:
        median_value = X[col].median()
        if pd.isna(median_value):
            X[col] = X[col].fillna(0)
            print(f"⚠️ Column '{col}' has no values - using 0 as default")
        else:
            X[col] = X[col].fillna(median_value)
    
    if len(X_df) >= 5:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    else:
        X_train, X_test, y_train, y_test = X, X[:0], y, y[:0]
    
    print(f"📊 Training on {len(X_train)} samples, testing on {len(X_test)} samples...")
    
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    
    print("\n✅ Model Training Complete!")
    
    if len(X_test) > 0:
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)[:, 1]
        
        print("\n📈 Classification Report:")
        print(classification_report(y_test, y_pred, zero_division=0))
        
        try:
            auc_score = roc_auc_score(y_test, y_pred_proba)
            print(f"\n🎯 ROC AUC Score: {auc_score:.4f}")
        except:
            print("\n⚠️ Could not calculate ROC AUC (may need more diverse data)")
        
        print("\n🔢 Confusion Matrix:")
        print(confusion_matrix(y_test, y_pred))
    else:
        print("\n⚠️ Skipping evaluation metrics (insufficient test data)")
    
    print(f"\n💾 Saving model to {model_path}...")
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump({
        'model': model,
        'feature_columns': feature_columns
    }, model_path)
    
    print("✅ Model saved successfully!")
    
    return model

def load_model(model_path='models/random_forest.joblib'):
    if not os.path.exists(model_path):
        print(f"⚠️ Model not found at {model_path}")
        return None, None
    
    print(f"📥 Loading model from {model_path}...")
    model_data = joblib.load(model_path)
    return model_data['model'], model_data['feature_columns']

def get_feature_importance(model, feature_columns):
    if model is None:
        return {}
    
    importances = model.feature_importances_
    feature_importance_dict = dict(zip(feature_columns, importances))
    return dict(sorted(feature_importance_dict.items(), key=lambda x: x[1], reverse=True))

def get_model_metrics(donors_df, recipients_df, model_path='models/random_forest.joblib'):
    """Get comprehensive model evaluation metrics including ROC and confusion matrix"""
    model, feature_columns = load_model(model_path)
    if model is None:
        return None
    
    X_df, y = create_features(donors_df, recipients_df)
    if len(X_df) == 0:
        return None
    
    X = X_df[feature_columns].copy()
    for col in X.columns:
        median_value = X[col].median()
        X[col] = X[col].fillna(median_value if not pd.isna(median_value) else 0)
    
    if len(X_df) < 5:
        X_train, X_test, y_train, y_test = X, X[:0], y, y[:0]
    else:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    metrics = {}
    
    if len(X_test) > 0:
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)[:, 1]
        
        metrics['confusion_matrix'] = confusion_matrix(y_test, y_pred).tolist()
        metrics['classification_report'] = classification_report(y_test, y_pred, zero_division=0, output_dict=True)
        
        try:
            fpr, tpr, thresholds = roc_curve(y_test, y_pred_proba)
            metrics['roc_curve'] = {
                'fpr': fpr.tolist(),
                'tpr': tpr.tolist(),
                'auc_score': roc_auc_score(y_test, y_pred_proba)
            }
        except:
            metrics['roc_curve'] = None
    
    metrics['feature_importance'] = get_feature_importance(model, feature_columns)
    metrics['n_samples'] = len(X)
    metrics['n_features'] = len(feature_columns)
    
    return metrics
