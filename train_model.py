import pandas as pd
import seaborn as sns
import joblib
import os
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler


#Importacion de los datos

data = pd.read_parquet("/Users/imyairgonzalez/.cache/kagglehub/datasets/amarzouyoussef/pima-indians-diabetes/versions/6/pima-indians-diabetes.parquet")

#codificacion de variables X,y

data["class"] = data["class"].cat.codes
data["class"] = data["class"].astype(int)   
y = data["class"]
X = data.iloc[:,:-1]

#Creacion del Split de entrenamiento

X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.33, random_state=42)

#Creacion de Pipeline de Entrenamiento

pipe = Pipeline([('estandarizar',StandardScaler()),('modelo_lr',LogisticRegression())])

#Entrenamiento
pipe.fit(X_train,y_train)
score_model= pipe.score(X_test,y_test)
print("Score de: ",score_model)

#Guardalo del Modelo
os.makedirs('app',exist_ok=True)
joblib.dump(pipe,'app/prediction_diabetes.pkl')
print("Modelo Entrenado y guardado.")
