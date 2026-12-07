
# MLOps Flask Diabetes Prediction

## Project Overview

This project demonstrates an end-to-end Machine Learning Operations (MLOps) workflow using a Flask application to predict diabetes disease progression.

The project includes model training, a REST API, automated testing, code linting, and CI/CD pipelines.

## Technologies Used

- Python 3.11
- Flask
- Scikit-learn
- Pandas and NumPy
- Joblib
- Pytest
- Flake8
- GitHub Actions
- Azure DevOps
- Azure App Service

## Project Structure

- `app.py`: Flask prediction API
- `diabetes_model.pkl`: Trained machine learning model
- `requirements.txt`: Project dependencies
- `test_app.py`: Unit tests
- `Procfile`: Application startup configuration
- `make_predict_azure_app.sh`: Script to send prediction requests
- `azure-pipelines.yml`: Azure DevOps pipeline
- `.github/workflows/ci.yml`: GitHub Actions workflow

## Model

A Random Forest Regressor was trained using the Scikit-learn diabetes dataset.

- Dataset size: 442 records
- Training samples: 353
- Testing samples: 89
- Number of input features: 10
- Mean Squared Error: 2952.01
- R-squared: 0.4428

## Run Locally

Install the dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask application:

```bash
python app.py
```

The application runs at:

`http://localhost:5000`

## Run Tests

```bash
python -m pytest test_app.py -v
```

Run code linting:

```bash
flake8 app.py test_app.py --count --select=E9,F63,F7,F82 --show-source --statistics
```

## CI/CD

### GitHub Actions

The GitHub Actions workflow automatically installs dependencies, runs Flake8, and executes unit tests.

### Azure DevOps

The Azure DevOps pipeline successfully completed the Build and Test stage, including dependency installation, linting, and unit tests.

### Azure Deployment Status

The Azure App Service deployment could not be completed because the Azure for Students subscription had no available F1 App Service quota in the tested regions.

The deployment stage is temporarily disabled in the pipeline. No successful cloud deployment is claimed.

## Author

MLOps Student Project - Willis College
