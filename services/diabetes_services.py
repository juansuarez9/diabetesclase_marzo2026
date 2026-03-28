import pickle
import numpy as np

from schemas.diabetes_schema import PatientDiabetesData

with open('RFDiabetesv132.pkl','rb') as file:
    RF_model2 = pickle.load(file)

labels = ['sano', 'diabetes']

def diabetes_prediction(data: PatientDiabetesData):
    
    xin = np.array([
        data.Pregnancies, 
        data.Glucose, 
        data.BloodPressure, 
        data.SkinThickness, 
        data.Insulin, 
        data.bmi, 
        data.DiabetesPedigreeFunction, 
        data.Age
        ]).reshape(1, 8)
    
    prediction = RF_model2.predict(xin)

    print("xin shape:", xin.shape)
    print(labels[prediction[0]])
    return labels[prediction[0]]