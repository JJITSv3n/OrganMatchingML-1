import numpy as np
import pandas as pd
from geopy.distance import geodesic
import warnings
warnings.filterwarnings('ignore')

def calculate_hla_match_score(donor_hla, recipient_hla):
    if pd.isna(donor_hla) or pd.isna(recipient_hla):
        return 0.5
    
    if not donor_hla or not recipient_hla:
        return 0.5
    
    donor_alleles = str(donor_hla).upper().replace(' ', '').split(',')
    recipient_alleles = str(recipient_hla).upper().replace(' ', '').split(',')
    
    if len(donor_alleles) == 0 or len(recipient_alleles) == 0:
        return 0.5
    
    matches = sum(1 for allele in donor_alleles if allele in recipient_alleles)
    total = max(len(donor_alleles), len(recipient_alleles))
    
    return matches / total if total > 0 else 0.5

def check_blood_compatibility(donor_bg, recipient_bg):
    if pd.isna(donor_bg) or pd.isna(recipient_bg):
        return 0
    
    compatibility_matrix = {
        'O+': ['O+', 'A+', 'B+', 'AB+'],
        'O-': ['O+', 'O-', 'A+', 'A-', 'B+', 'B-', 'AB+', 'AB-'],
        'A+': ['A+', 'AB+'],
        'A-': ['A+', 'A-', 'AB+', 'AB-'],
        'B+': ['B+', 'AB+'],
        'B-': ['B+', 'B-', 'AB+', 'AB-'],
        'AB+': ['AB+'],
        'AB-': ['AB+', 'AB-']
    }
    
    donor_bg = str(donor_bg).strip().upper()
    recipient_bg = str(recipient_bg).strip().upper()
    
    if donor_bg not in compatibility_matrix:
        return 0
    
    return 1 if recipient_bg in compatibility_matrix.get(donor_bg, []) else 0

def calculate_gps_distance(donor_lat, donor_lon, recipient_lat, recipient_lon):
    if pd.isna(donor_lat) or pd.isna(donor_lon) or pd.isna(recipient_lat) or pd.isna(recipient_lon):
        return np.nan
    
    try:
        donor_coords = (float(donor_lat), float(donor_lon))
        recipient_coords = (float(recipient_lat), float(recipient_lon))
        return geodesic(donor_coords, recipient_coords).kilometers
    except:
        return np.nan

def calculate_organ_freshness_score(storage_hours, organ_type):
    max_storage_times = {
        'Kidney': 36,
        'Liver': 12,
        'Heart': 6,
        'Lung': 8,
        'Intestine': 6
    }
    
    if pd.isna(storage_hours):
        return 0
    
    if not organ_type or str(organ_type).strip() == '':
        return 0
    
    organ_type_normalized = str(organ_type).strip().capitalize()
    
    if organ_type_normalized not in max_storage_times:
        return 0
    
    storage_hours = float(storage_hours)
    max_hours = max_storage_times[organ_type_normalized]
    
    score = (1 - storage_hours / max_hours) * 100
    
    return max(0, min(100, score))

def calculate_medical_risk_score(diabetes, hypertension, smoking, alcohol):
    risk = 0
    if not pd.isna(diabetes) and diabetes == 1:
        risk += 0.25
    if not pd.isna(hypertension) and hypertension == 1:
        risk += 0.25
    if not pd.isna(smoking) and smoking == 1:
        risk += 0.25
    if not pd.isna(alcohol) and alcohol == 1:
        risk += 0.25
    return risk

def calculate_gender_compatibility(donor_gender, recipient_gender):
    if pd.isna(donor_gender) or pd.isna(recipient_gender):
        return 0.7
    
    if not donor_gender or not recipient_gender or str(donor_gender).strip() == '' or str(recipient_gender).strip() == '':
        return 0.7
    
    donor_gender_normalized = str(donor_gender).strip().lower()
    recipient_gender_normalized = str(recipient_gender).strip().lower()
    
    if donor_gender_normalized == recipient_gender_normalized:
        return 0.8
    else:
        return 0.6

def log_to_db_if_available(message, level='warning', category='training'):
    """Try to log to database if Flask app context is available"""
    try:
        from flask import current_app
        if current_app:
            from models import db, SystemLog
            log_entry = SystemLog(message=message, level=level, category=category)
            db.session.add(log_entry)
            db.session.commit()
    except:
        pass

def create_features(donors_df, recipients_df):
    features = []
    labels = []
    
    for _, recipient in recipients_df.iterrows():
        for _, donor in donors_df.iterrows():
            if donor['organ_type'] != recipient['organ_needed']:
                continue
            
            feature_dict = {}
            
            feature_dict['hla_match_score'] = calculate_hla_match_score(
                donor.get('hla_typing'), 
                recipient.get('hla_typing')
            )
            
            feature_dict['blood_group_compatible'] = check_blood_compatibility(
                donor.get('blood_group'), 
                recipient.get('blood_group')
            )
            
            feature_dict['organ_freshness_score'] = calculate_organ_freshness_score(
                donor.get('organ_storage_hours'),
                donor['organ_type']
            )
            
            feature_dict['gps_distance_km'] = calculate_gps_distance(
                donor.get('latitude'), donor.get('longitude'),
                recipient.get('latitude'), recipient.get('longitude')
            )
            
            feature_dict['age_difference'] = abs(
                float(donor.get('age', 0) or 0) - float(recipient.get('age', 0) or 0)
            )
            
            feature_dict['organ_size_difference'] = abs(
                float(donor.get('organ_size', 0) or 0) - float(recipient.get('organ_size_needed', 0) or 0)
            )
            
            donor_bmi_value = donor.get('bmi')
            if pd.isna(donor_bmi_value) or donor_bmi_value == 0 or donor_bmi_value == '':
                msg = f"⚠ Missing BMI value for donor {donor['id']} — using average."
                print(msg)
                log_to_db_if_available(msg)
                feature_dict['donor_bmi'] = 0
            else:
                feature_dict['donor_bmi'] = float(donor_bmi_value)
            
            recipient_bmi_value = recipient.get('bmi')
            if pd.isna(recipient_bmi_value) or recipient_bmi_value == 0 or recipient_bmi_value == '':
                msg = f"⚠ Missing BMI value for recipient {recipient['id']} — using average."
                print(msg)
                log_to_db_if_available(msg)
                feature_dict['recipient_bmi'] = 0
            else:
                feature_dict['recipient_bmi'] = float(recipient_bmi_value)
            
            feature_dict['donor_medical_risk'] = calculate_medical_risk_score(
                donor.get('diabetes'), donor.get('hypertension'),
                donor.get('smoking'), donor.get('alcohol')
            )
            
            feature_dict['recipient_medical_risk'] = calculate_medical_risk_score(
                recipient.get('diabetes'), recipient.get('hypertension'),
                0, 0
            )
            
            feature_dict['urgency_level'] = float(recipient.get('urgency_level', 1) or 1)
            
            feature_dict['gender_compatible'] = calculate_gender_compatibility(
                donor.get('gender'),
                recipient.get('gender')
            )
            
            feature_dict['donor_id'] = donor['id']
            feature_dict['recipient_id'] = recipient['id']
            
            features.append(feature_dict)
            
            compatibility_score = (
                feature_dict['hla_match_score'] * 0.3 +
                feature_dict['blood_group_compatible'] * 0.3 +
                feature_dict['organ_freshness_score'] * 0.2 +
                (1 - min(feature_dict['donor_medical_risk'], 1)) * 0.1 +
                (1 - min(feature_dict['recipient_medical_risk'], 1)) * 0.1
            )
            
            label = 1 if compatibility_score > 0.6 else 0
            labels.append(label)
    
    return pd.DataFrame(features), labels
