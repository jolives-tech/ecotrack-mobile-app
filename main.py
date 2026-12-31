from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="EcoTrack Carbon Engine")

# Carbon emission multipliers (kg of CO2 per unit)
CARBON_FACTORS = {
    "driving_gas": 0.404,  # per mile
    "electricity": 0.384,  # per kWh
    "flight": 0.133        # per mile per passenger
}

class CarbonLog(BaseModel):
    activity_type: str
    quantity: float

@app.post("/calculate")
def calculate_footprint(log: CarbonLog):
    # Retrieve matching multiplier, default to 0 if category unrecognized
    factor = CARBON_FACTORS.get(log.activity_type, 0.0)
    total_co2 = round(log.quantity * factor, 2)
    
    return {
        "activity": log.activity_type,
        "quantity": log.quantity,
        "co2_emitted_kg": total_co2,
        "status": "success"
    }
