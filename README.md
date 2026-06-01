## Intent Classifier API
A simple FastAPI-based Intent Classifier using Machine Learning and PostgreSQL.

## Features
  1. FastAPI REST API
  2. Intent Classification Intent Classifier API
  3. PostgreSQL Database Integration
  4. Confidence Score Prediction
  5. Keyword Extraction
  6. GET and POST Endpoints
  7. Swagger API Documentation
  8. Unit Testing with Pytest

## Create Virtual Environment
python -m venv venv

## Activate Environment
venv\Scripts\activate

## Install Dependencies
pip install -r requirements.txt

## Create database:
CREATE DATABASE intent_classifier_db;

## Update .env file:
DATABASE_URL="postgresql://postgres:eagle@localhost:5432/intent_classifier_db"

## Run Application
python run.py

## Server runs on:
http://127.0.0.1:8000

## Swagger Documentation
http://127.0.0.1:8000/docs

## Run Tests
python -m pytest

## Technologies Used
  1. FastAPI
  2. Scikit-learn
  3. PostgreSQL
  4. SQLAlchemy
  5. Pytest
  6. Uvicorn