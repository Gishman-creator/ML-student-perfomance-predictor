from django.shortcuts import render

import joblib
import numpy as np
import os
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Using absolute path to ensure the model loads correctly regardless of where the server starts
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'performance', 'model.pkl')

try:
    model = joblib.load(MODEL_PATH)
except FileNotFoundError:
    model = None
    print(f"Warning: Model file not found at {MODEL_PATH}")

@api_view(['GET', 'POST'])
def predict_performance(request):
    if request.method == 'GET':
        return render(request, 'performance/index.html')

    data = request.data

    # Prepare features for the model
    features = np.array([[
        data['hours_studied'],
        data['previous_scores'],
        1 if data['extracurricular'] else 0, # Convert Boolean to 1/0
        data['sleep_hours'],
        data['sample_papers'],
    ]])

    # Unrealistic Input Checks
    sleep_hrs = data.get('sleep_hours', 0)
    hours_studied = data.get('hours_studied', 0)
    sample_papers = data.get('sample_papers', 0)
    
    if (sleep_hrs == 0 or sleep_hrs > 16) or (hours_studied > 16) or (sample_papers > 20):
         return Response({
            'predicted_performance_index': 0,
            'message': 'Unrealistic Inputs'
        })

    # Make prediction
    prediction = model.predict(features)[0]

    # Additional Logic: Penalize for low sleep hours to reflect realistic biological constraints
    # If sleep is critically low (< 4 hours), impose a moderate penalty
    if sleep_hrs < 4:
        prediction -= 30
    # If sleep is low (4-5 hours), impose a minor penalty  
    elif sleep_hrs < 6:
        prediction -= 10 
        
    # Ensure the prediction remains within reasonable bounds (0-100)
    prediction = max(0, min(100, prediction))

    return Response({
        'predicted_performance_index': round(float(prediction), 2)
    })