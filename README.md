# Student Performance Prediction

This project is a machine learning-based web application built with Django that predicts student performance based on various factors such as hours studied, previous scores, extracurricular activities, and sleep hours.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation Guide

Follow these steps to set up the project locally.

### 1. Clone the Repository (if applicable)

```bash
git clone https://github.com/Gishman-creator/ML-student-perfomance-predictor
cd ML-student-perfomance-predictor
```

### 2. Create a Virtual Environment

It is best practice to run Python projects in a virtual environment to isolate dependencies.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Install the required packages listed in `requirements.txt`.

```bash
pip install -r requirements.txt
```

### 4. Run Database Migrations

Initialize the database.

```bash
python manage.py migrate
```

## Running the Application

To start the development server, run:

```bash
python manage.py runserver
```

You should see output indicating the server is running at `http://127.0.0.1:8000/`.

## Using the API

The project exposes an endpoint to predict performance.

### Visit the API / Web Interface

Open your web browser and navigate to:

[http://127.0.0.1:8000/api/performance/](http://127.0.0.1:8000/api/performance/)

- **GET Request**: Renders the prediction interface (if configured).
- **POST Request**: Accepts JSON data to return a prediction.

### Example JSON Payload for POST

```json
{
    "hours_studied": 5,
    "previous_scores": 85,
    "extracurricular": true,
    "sleep_hours": 7,
    "sample_papers": 4
}
```
