# Tutorial: Creación de un Pipeline ML con Airflow y Docker 🛠️

Este tutorial detalla cómo construir desde cero un entorno de orquestación de datos para Machine Learning.

## 1. Requisitos Previos
- Docker y Docker Compose instalados.
- Python 3.9+ (opcional para desarrollo local).
- Conocimientos básicos de Python y Docker.

## 2. Estructura del Proyecto
Es fundamental mantener una estructura organizada para que Docker pueda montar los volúmenes correctamente:

```text
taller_airflow/
├── dags/                # Aquí residen los scripts de Airflow (DAGs)
│   └── ml_pipeline.py
├── data/                # Carpeta para almacenar CSVs y modelos (.pkl)
├── docker-compose.yml   # Configuración de los contenedores
├── requirements.txt     # Librerías necesarias (Pandas, Scikit-learn)
└── .env                 # Variables de entorno para permisos
```

## 3. Configuración de Docker 🐳
El archivo `docker-compose.yml` define cómo se ejecutan los servicios de Airflow. 

### Puntos Clave:
- **Imágenes**: Usamos `apache/airflow:2.8.1`.
- **Volúmenes**: Mapeamos `./dags` y `./data` de nuestra PC a `/opt/airflow/dags` y `/opt/airflow/data` dentro del contenedor. Esto permite que Airflow vea nuestro código y guarde archivos en nuestra PC.
- **Dependencias**: Usamos `_PIP_ADDITIONAL_REQUIREMENTS` para instalar `pandas` y `scikit-learn` automáticamente al iniciar.

## 4. El DAG de Machine Learning 🤖
El archivo `dags/ml_pipeline.py` contiene la lógica del taller. Se divide en tres tareas principales:

1.  **Extraer Datos**: Descarga el dataset *California Housing* usando `sklearn`.
2.  **Transformar Datos**: Limpia valores nulos y escala las variables numéricas usando `StandardScaler`. Guarda el `scaler.pkl` para futuras predicciones.
3.  **Entrenar Modelo**: Divide los datos en entrenamiento/prueba, entrena una `LinearRegression` y guarda el modelo (`modelo.pkl`) junto con sus métricas (`metricas.txt`).

## 5. Paso a Paso: Ejecución
1.  **Entorno Virtual (Opcional Local)**:
    Si deseas probar el código fuera de Docker:
    ```bash
    python -m venv venv
    source venv/bin/activate  # o venv\Scripts\activate en Windows
    pip install -r requirements.txt
    ```

2.  **Iniciar Airflow**:
    ```bash
    docker-compose up -d
    ```

3.  **Monitoreo**:
    Entra a `http://localhost:8080`. Verás el DAG `ml_california_pipeline`. Al ejecutarlo (Trigger), podrás ver en tiempo real cómo pasan los datos por cada etapa.

## 6. Resultados Esperados
Tras la ejecución exitosa, en tu carpeta `data/` local verás:
- `raw.csv`: Datos originales.
- `clean.csv`: Datos procesados.
- `modelo.pkl`: Tu modelo listo para producción.
- `scaler.pkl`: El escalador para normalizar nuevos datos.
- `metricas.txt`: El rendimiento del modelo (R2 Score y MAE).

## 7. Despliegue de la Aplicación de Predicción 🌐
Para cerrar el ciclo de vida del proyecto, hemos añadido una **Prediction App** que permite usar el modelo entrenado de forma interactiva.

### Componentes de la App:
- **Backend (FastAPI)**: Un servidor web ligero que expone endpoints para consultar métricas y realizar predicciones. Carga los archivos `.pkl` de la carpeta `data/` cada vez que se solicita una predicción.
- **Frontend (Glassmorphic UI)**: Una interfaz moderna diseñada con HTML5, CSS3 y JavaScript. Utiliza efectos de desenfoque de fondo y gradientes para ofrecer una experiencia de usuario premium.

### Cómo funciona:
1.  **Carga de Métricas**: Al abrir la app, el navegador consulta el endpoint `/api/metrics` para mostrar qué tan preciso es el modelo actual.
2.  **Formulario de Entrada**: El usuario ingresa las características de una vivienda (Ingreso medio, Edad de la casa, etc.).
3.  **Procesamiento**: El backend recibe los datos, los normaliza usando el `scaler.pkl` guardado por Airflow y ejecuta la predicción con el `modelo.pkl`.
4.  **Respuesta Visual**: El precio resultante se muestra con una animación fluida en pantalla.

Puedes acceder a esta aplicación en: [http://localhost:8000](http://localhost:8000)

---
> [!TIP]
> Si deseas cambiar el dataset, puedes modificar la función `extraer_datos` en el DAG para usar `load_diabetes()` o cualquier otro dataset de sklearn.
