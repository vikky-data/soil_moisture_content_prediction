import numpy as np 
import pandas as pd 
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline



data = {"soil_texture":["clay","sandy","loam","silty","gravelly","clay",
                        "silty","loam","sandy","clay","silty","gravelly","loam",
                        "clay","sandy","silty","loam"," clay","gravelly","silty"],
         "dry_density":[1.78,1.65,1.70,1.62,1.92,1.74,1.60,1.69,1.68,1.80,
                        1.63,1.88,1.72,1.76,1.66,1.61,1.71,1.79,1.90,1.64],
         "specific_gravity":[2.72,2.60,2.66,2.61,2.74,2.76,2.59,2.67,2.63,2.73,2.60,
                             2.71,2.68,2.74,2.62,2.60,2.65,2.75,2.72,2.61],
          "liquid_limit":[58,24,36,48,28,62,44,34,26,65,46,30,38,60,22,50,33,63,27,47],
          "plastic_limit":[32,14,20,26,12,35,23,18,16,38,24,15,21,34,13,27,19,36,14,24],
          "maximum_dry_density":[1.80,1.68,1.73,1.64,1.95,1.77,1.63,1.72,1.70,1.82,1.65,1.91,1.75,1.79,1.69,1.63,
                                 1.74,1.81,1.93,1.66],
          "optimum_moisture_content":[19,12,16,17,11,20,16,15,13,21,17,12,16,19,11,18,15,20,12,17],
          "compaction_method":["modified proctor","standard proctor","standard proctor","modified proctor","standard proctor","modified proctor",
                               "standard proctor","standard proctor","standard proctor","modified proctor","modified proctor","standard proctor","modified proctor",
                               "modified proctor","standard proctor","modified proctor","standard proctor","modified proctor","standard proctor","modified proctor"],
          "moisture_content":[27,15,18,23,14,29,22,17,16,31,24,15,19,28,14,25,18,30,14,23]}


df = pd.DataFrame(data)
df.head()

x = df[["soil_texture","dry_density","specific_gravity","liquid_limit","plastic_limit","maximum_dry_density",
        "optimum_moisture_content","compaction_method"]]

y = df ["moisture_content"]

x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)


numeric_features =["dry_density","specific_gravity","liquid_limit","plastic_limit","maximum_dry_density",
        "optimum_moisture_content"]

categorical_features =["soil_texture","compaction_method"]

#preprocessing the features 

numeric_preprocessing  = Pipeline(steps=[
    ("impute",SimpleImputer(strategy="mean")),
     ("scaling",StandardScaler())
])

categorical_preprocessing = Pipeline(steps=[
    ("impute",SimpleImputer(strategy="most_frequent")),
    ("encoding",OneHotEncoder(handle_unknown="ignore"))
])

#transforming the features 

preprocessor = ColumnTransformer(transformers=[
    ("num",numeric_preprocessing,numeric_features),
    ("cat",categorical_preprocessing,categorical_features)
],verbose=True,remainder="passthrough")

model = LinearRegression()

model = Pipeline(steps=[
    ("transform",preprocessor),
    ("lr",model)
])

model.fit(x_train,y_train)

predicts = model.predict(x_test)
print(predicts)

save = joblib.dump(model,"moisture_content.pkl")
save