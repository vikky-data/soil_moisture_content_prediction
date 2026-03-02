from fastapi import FastAPI, Depends
import numpy as np
import pandas as pd 
import joblib 
from schema import User
from db import get_db
from sqlalchemy.orm import Session
from save import save_prediction


model = joblib.load("moisture_content.pkl")

app = FastAPI()

@app.get("/")
def begin():
    return {"message":"welcome"}

@app.post("/predict")
def inform(data:User,db:Session=Depends(get_db)):

    df = pd.DataFrame([data.dict()])

    model_prediction = model.predict(df)

    new_value = int(model_prediction[0])


    save_prediction(data=data,db=db,new_value=new_value)
    
    return {"Prediction": new_value}
    """
    features = [[data.soil_texture,data.dry_density,data.specific_gravity,data.liquid_limit,
                 data.plastic_limit,data.maximum_dry_density,data.optimum_moisture_content,
                 data.compaction_method]]
    df = pd.DataFrame(features)

    prediction = model.predict(df)

    return {"predictions":prediction}
    """
    
    