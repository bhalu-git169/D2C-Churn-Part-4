from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
import joblib
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Initialize the FastAPI app
app = FastAPI(
    title="D2C Customer Churn Intelligence API",
    description="API for predicting 60-day customer churn risk using a Random Forest model.",
    version="1.0.0"
)

# Load the trained machine learning model
try:
    model = joblib.load("model.pkl")
except Exception as e:
    print(f"Error loading model: {e}. Ensure model.pkl is in the root directory.")

# ==========================================
# 1. PYDANTIC INPUT VALIDATION MODELS
# ==========================================
# We define the expected input features based on the top features from our EDA/Model
class CustomerFeatures(BaseModel):
    total_spend: float = Field(..., description="Total monetary amount spent by the customer")
    total_tickets: float = Field(..., description="Total number of support tickets submitted")
    total_events: float = Field(..., description="Total number of web/app engagement events")
    total_orders: float = Field(..., description="Total number of historical orders")
    # Note: In a full production environment, you would list all 21 features here. 
    # For this capstone MVP, the API will accept any additional kwargs to fulfill the feature array.
    
    class Config:
        extra = "allow" # Allows passing the one-hot encoded fields (like skin_type_Oily) dynamically

class BatchCustomerFeatures(BaseModel):
    customers: List[CustomerFeatures]

# ==========================================
# 2. API ENDPOINTS
# ==========================================

# GET /health - Simple health check endpoint
@app.get("/health", tags=["System"])
def health_check():
    return {"status": "ok", "message": "Churn Scoring API is healthy and running."}

# POST /predict - Score a single customer
@app.post("/predict", tags=["Prediction"])
def predict_churn(customer: CustomerFeatures):
    try:
        # Convert Pydantic model payload to a DataFrame (1 row)
        input_data = customer.dict()
        df_input = pd.DataFrame([input_data])
        
        # Ensure the input matches the model's expected columns (fill missing with 0 safely)
        # Using the feature names extracted from the model during training
        expected_features = model.feature_names_in_
        for col in expected_features:
            if col not in df_input.columns:
                df_input[col] = 0
                
        # Reorder columns to match exactly what the model was trained on
        df_input = df_input[expected_features]
        
        # Generate predictions
        probability = model.predict_proba(df_input)[0][1]
        
        # Apply our custom business threshold (0.40) from Part 3!
        predicted_class = 1 if probability >= 0.40 else 0
        
        # Determine risk level and explanation
        risk_level = "High" if probability >= 0.40 else "Low"
        explanation = "Elevated churn risk detected based on engagement and support friction." if risk_level == "High" else "Customer shows stable retention patterns."
        
        return {
            "churn_probability": round(float(probability), 4),
            "predicted_class": int(predicted_class),
            "risk_level": risk_level,
            "risk_explanation": explanation
        }
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction error: {str(e)}")

# POST /batch_predict - Score multiple customers at once
@app.post("/batch_predict", tags=["Prediction"])
def batch_predict_churn(batch: BatchCustomerFeatures):
    results = []
    # Loop through each customer in the batch and score them
    for customer in batch.customers:
        # We reuse the single prediction logic to ensure consistency
        prediction = predict_churn(customer)
        results.append(prediction)
        
    return {"batch_results": results}