# Pipeline ML con Airflow & Docker 🚀

[![Author](https://img.shields.io/badge/Author-Feibert%20Guzm%C3%A1n-blue?style=for-the-badge&logo=github)](https://github.com/FeibertGuzman)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/feibert-alirio-guzm%C3%A1n-p%C3%A9rez-3a0a5b1a/)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)](https://wa.me/3144814714)
![Airflow](https://img.shields.io/badge/Apache%20Airflow-017CEE?style=for-the-badge&logo=Apache%20Airflow&logoColor=white)
![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)

Este repositorio contiene un taller práctico para implementar un **Pipeline de Machine Learning** automatizado utilizando **Apache Airflow** y **Docker**. El proyecto utiliza el dataset *California Housing* de `scikit-learn` para predecir precios de viviendas de forma profesional y escalable.

## 📋 Contenido del Proyecto
- **DAG de Airflow**: Orquestación de tareas (Extracción, Transformación, Entrenamiento).
- **Docker Compose**: Infraestructura completa de Airflow (Webserver, Scheduler, Postgres).
- **Dataset**: California Housing (Auto-contenido).
- **Landing Page**: Interfaz visual premium para explicar el proyecto.
- **Tutorial**: Guía detallada paso a paso en [.md](./tutorial.md).

## 🛠️ Requisitos
- Docker y Docker Compose instalados.
- Git (para clonar el repositorio).

## 🚀 Instalación y Uso

### 1. Clonar el repositorio
```bash
git clone https://github.com/FeibertGuzman/pipeline-ml.git
cd pipeline-ml
```

### 2. Configurar permisos (Linux/Mac)
```bash
echo -e "AIRFLOW_UID=$(id -u)" > .env
```

### 3. Lanzar la infraestructura
```bash
docker-compose up -d
```

### 4. Acceder a la plataforma
- **Airflow UI**: [http://localhost:8080](http://localhost:8080)
- **Prediction App**: [http://localhost:8000](http://localhost:8000)
- **Usuario**: `airflow`
- **Contraseña**: `airflow`
- **Landing Page**: Abre `index.html` (Local) para ver la presentación del proyecto.

## 🚀 Aplicación de Predicción (Nueva!)
Hemos integrado una interfaz web premium construida con **FastAPI** y **Vanilla JS**. Esta aplicación:
1. Lee el modelo entrenado y el escalador directamente desde la carpeta `./data`.
2. Muestra las métricas del último entrenamiento.
3. Permite ingresar datos de una vivienda y obtener una predicción de precio instantánea con animaciones fluidas.

## 📖 Tutorial Detallado
Para una explicación técnica profunda sobre la creación del contenedor, el entorno virtual y la lógica del modelo, consulta el [TUTORIAL.md](./tutorial.md).

---
### Perfil del Instructor
**Feibert Alirio Guzmán Pérez**  
*Especialista en Inteligencia Artificial & Ingeniería de Datos*  
📞 **Contacto**: [+57 314 4814714](https://wa.me/3144814714)  
🌐 **Desarrollo Web & IA**  
