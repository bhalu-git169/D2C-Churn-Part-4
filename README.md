# Part 4: FastAPI Churn Scoring Service

## Project Overview
This repository contains Part 4 of the D2C Customer Churn Intelligence Capstone. It wraps the Random Forest churn prediction model into a deployable FastAPI service.

## Repository Contents
* `app/main.py`: The FastAPI application code.
* `model.pkl`: The serialized Random Forest model.
* `test_api.py`: Automated Pytest suite containing 3 API test cases.
* `monitoring_plan.md`: Post-deployment tracking and responsible AI usage guidelines.
* `requirements.txt`: Python dependencies.

## Setup Instructions
1. Clone this repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the API server locally: `uvicorn app.main:app --reload`
4. Access the interactive documentation at `http://127.0.0.1:8000/docs`

## Running Tests
Run the test suite using the command: `pytest test_api.py`

## Sample Request (POST `/predict`)
```json
{
  "total_spend": 2500.00,
  "total_tickets": 1,
  "total_events": 5,
  "total_orders": 3
}