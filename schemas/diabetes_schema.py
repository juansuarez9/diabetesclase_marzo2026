from pydantic import BaseModel

class PatientData(BaseModel):
    first_name: str
    last_name: str

class PatientDiabetesData(BaseModel):
    first_name: str
    last_name: str
    Pregnancies: int
    Glucose: int
    BloodPressure: int	
    SkinThickness: int	
    Insulin: int	
    bmi: float	
    DiabetesPedigreeFunction: float	
    Age: int	

class PatientDiabetesOutput(BaseModel):
    first_name: str
    last_name: str
    prediction: str