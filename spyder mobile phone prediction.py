# -*- coding: utf-8 -*-
"""
Created on Thu Oct  2 20:32:36 2025

@author: Benjamin
"""

from joblib import load
import pandas as pd

# Load the saved model
loaded_model = load(r"C:/Users/Benjamin/Desktop/my mobile phone prediction price/phone_price_model.joblib")

# Prepare input
new_phone = pd.DataFrame([{
    'Screen Size (inches)': 6.2,
    'RAM (GB)': 4,
    'Storage (GB)': 64,
    'Battery Capacity (mAh)': 4000,
    'Camera Quality (MP)': 48
}])

# Predict
new_predicted_price = loaded_model.predict(new_phone)

print(f"Predicted Price for New Phone: ${new_predicted_price[0]:.2f}")