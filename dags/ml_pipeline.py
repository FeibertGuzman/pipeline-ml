from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error
from sklearn.preprocessing import StandardScaler
import joblib
import os

DATA_PATH = '/opt/airflow/data'

def extraer_datos():
    print("Descargando dataset California Housing de sklearn...")
    housing = fetch_california_housing(as_frame=True)
    df = housing.frame
    df.rename(columns={'MedHouseVal': 'precio'}, inplace=True)
    # Ensure data path exists (though it should be mounted)
    if not os.path.exists(DATA_PATH):
        os.makedirs(DATA_PATH)
    df.to_csv(f'{DATA_PATH}/raw.csv', index=False)
    print(f"Extracción completa. Filas: {len(df)}, Columnas: {df.columns.tolist()}")

def transformar_datos():
    print("Iniciando transformación...")
    df = pd.read_csv(f'{DATA_PATH}/raw.csv')
    
    # Limpieza de nulos
    df = df.dropna()
    print(f"Filas después de limpiar nulos: {len(df)}")
    
    # Escalado de features numéricos
    scaler = StandardScaler()
    columnas_numericas = ['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms', 'Population', 'AveOccup']
    df[columnas_numericas] = scaler.fit_transform(df[columnas_numericas])
    
    # Guardar el scaler para usar en producción
    joblib.dump(scaler, f'{DATA_PATH}/scaler.pkl')
    
    df.to_csv(f'{DATA_PATH}/clean.csv', index=False)
    print("Transformación completa. Datos escalados.")

def entrenar_modelo():
    print("Iniciando entrenamiento...")
    df = pd.read_csv(f'{DATA_PATH}/clean.csv')
    
    X = df.drop('precio', axis=1)
    y = df['precio']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Predicción y métricas
    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    
    # Guardar modelo
    joblib.dump(model, f'{DATA_PATH}/modelo.pkl')
    
    # Guardar métricas
    with open(f'{DATA_PATH}/metricas.txt', 'w') as f:
        f.write(f'Dataset: California Housing - Sklearn\n')
        f.write(f'R2 Score: {r2:.4f}\n')
        f.write(f'MAE: {mae:.4f}\n')
        f.write(f'Filas entrenamiento: {len(X_train)}\n')
        f.write(f'Columnas usadas: {X.columns.tolist()}\n')
    
    print(f"Modelo entrenado. R2: {r2:.4f}, MAE: {mae:.4f}")

with DAG(
    dag_id='ml_california_pipeline',
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=['ml', 'sklearn', 'ingenieria_datos']
) as dag:
    
    tarea_extraer = PythonOperator(
        task_id='extraer_datos',
        python_callable=extraer_datos
    )
    
    tarea_transformar = PythonOperator(
        task_id='transformar_datos',
        python_callable=transformar_datos
    )
    
    tarea_entrenar = PythonOperator(
        task_id='entrenar_modelo',
        python_callable=entrenar_modelo
    )
    
    tarea_extraer >> tarea_transformar >> tarea_entrenar
