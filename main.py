
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np

# Load the trained model

ml = joblib.load("sale_prediction.pkl")


# Define input schema using Pydantic
class inp_data(BaseModel): # if you give int then u should wrtite int only in fastapi input 
    Tv: int
    Radio: int
    Newspaper: int

# Initialize FastAPI app
app = FastAPI()

# Root endpoint
@app.get('/')
def root_msg():
    return {"message": "Welcome to Sales Predictor"}

# Prediction endpoint
@app.post('/predict')
def prediction(data: inp_data):
    inputs = np.array([[data.Tv, data.Radio, data.Newspaper]])
    prediction = ml.predict(inputs)
    return {'Predicted Sales':(prediction[0])}

