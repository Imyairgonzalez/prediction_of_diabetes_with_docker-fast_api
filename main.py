from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()
model = joblib.load("app/prediction_diabetes.pkl")

class InputModel(BaseModel):
    preg:float
    plas:float	
    pres:float	
    skin:float	
    insu:float	
    mass:float	
    pedi:float	
    age:float


@app.post("/predict")
def predict(data:InputModel):
    input_data = np.array([[data.preg,data.plas,data.pres,data.skin,data.insu,
                           data.mass,data.pedi,data.age]])
    prediction = model.predict(input_data)
    return {"Prediccion del Modelo:",int(prediction[0])}


    