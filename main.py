from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import joblib

model = joblib.load('model.pkl')
model_svm = joblib.load('model.svm')
scaler = joblib.load('scaler.pkl')


class Customer(BaseModel):
    tenure: float
    MonthlyCharges: float
    TotalCharges: float
    Contract: str
    InternetService: str
    OnlineSecurity: str
    TechSupport: str


telco_app = FastAPI()


@telco_app.post('/predict/log')
async def predict_log(customer: Customer):
    pass


@telco_app.post('/predict/svm')
async def predict_svm(customer: Customer):
    pass


if __name__ == '__main__':
    uvicorn.run(telco_app, host='127.0.0.1', port=8000)