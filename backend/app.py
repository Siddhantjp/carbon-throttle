from fastapi import FastAPI
from pydantic import BaseModel
from inference import predict

app = FastAPI()

class InputData(BaseModel):
    load_level: int
    traffic_density: int
    resource_availability: int
    delay_risk: int

@app.post("/predict")
def get_prediction(data: InputData):
    result = predict(data.dict())
    return {"decision": result}