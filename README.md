#  Diabetes Prediction 
![Diabetes Prediction ](https://github.com/Imyairgonzalez/prediction_of_diabetes_with_docker-fast_api/blob/69edb4f35e516316f2ff285b07c0588c8537be66/body_predict.png)

In this repository applied EDA at the data, train a Machine Learning Model to predict diabetes with many features, later connect with an API and deploy with Docker.

## 🛠️ Tecnologías
* **Framework:** FastAPI, Uvicorn
* **Machine Learning:**  Scikit-Learn, Pandas, Numpy.

## 📁 Estructura
```text
├── Dockerfile
├── README.md
├── __pycache__
│   └── main.cpython-314.pyc
├── app
│   └── prediction_diabetes.pkl
├── eda.ipynb
├── main.py
├── requirements.txt
└── train_model.py
```

## ⚙️ Instalación y Uso

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Imyairgonzalez/prediction_of_diabetes_with_docker-fast_api
   cd prediction_of_diabetes_with_docker-fast_api
   ```

2. **Levantar el Stack:**
   ```bash
   docker build -t prediction_of_diabetes_with_docker-fast_api . 
   docker run -d -p 8000:8000 prediction_of_diabetes_with_docker-fast_api
   ```

3. **Conexicon al servicio:**
   ```
   http://http://0.0.0.0:8000/docs
   ```


## 🔌 Individual Predict.

**Entrada (`Request Body`):**
```json
{
  "sepal_length": 4,
  "sepal_width": 5,
  "petal_length": 7,
  "petal_width": 9
}
```
![Prediction ](https://github.com/Imyairgonzalez/prediction_of_diabetes_with_docker-fast_api/blob/69edb4f35e516316f2ff285b07c0588c8537be66/result_predict.png)


**Salida (`Response`):**
```json
{
  "prediction": 2
}
```


