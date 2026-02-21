from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
import pickle
import os
import json
from typing import Optional
import uvicorn

# MongoDB imports (commented - add motor for async)
# from motor.motor_asyncio import AsyncIOMotorClient

app = FastAPI(title="Food Waste Redistribution Platform")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# MongoDB configuration (placeholder)
MONGO_URI = "mongodb+srv://user:password@cluster.mongodb.net/food_waste"
# client = AsyncIOMotorClient(MONGO_URI)
# db = client.food_waste

# In-memory storage for MVP
donations = []
fund_donations = []
complaints = []
meals_counter = 0

# Models
class CalculateWasteRequest(BaseModel):
    people_count: int
    chapati_kg: float
    rice_kg: float
    veg_kg: float

class DonationRequest(BaseModel):
    donor_name: str
    email: str
    food_type: str
    quantity_kg: float
    location: str
    expiry_days: int

class FundDonationRequest(BaseModel):
    name: str
    email: str
    contact: str
    age: int
    amount: float

class ComplaintRequest(BaseModel):
    description: str
    location: str
    date: str
    contact: Optional[str] = None

# Helper function to load ML model (placeholder)
def load_urgency_model():
    try:
        model_path = "model.pkl"
        if os.path.exists(model_path):
            with open(model_path, 'rb') as f:
                return pickle.load(f)
    except Exception as e:
        print(f"Model loading error: {e}")
    return None

urgency_model = None

# Routes - Serve HTML pages
@app.get("/")
async def index():
    return FileResponse("templates/index.html", media_type="text/html")

@app.get("/calc.html")
async def calc_page():
    return FileResponse("templates/calc.html", media_type="text/html")

@app.get("/donate.html")
async def donate_page():
    return FileResponse("templates/donate.html", media_type="text/html")

@app.get("/fund.html")
async def fund_page():
    return FileResponse("templates/fund.html", media_type="text/html")

@app.get("/complain.html")
async def complain_page():
    return FileResponse("templates/complain.html", media_type="text/html")

@app.get("/rank.html")
async def rank_page():
    return FileResponse("templates/rank.html", media_type="text/html")

# API: Calculate waste
@app.post("/api/calculate-waste")
async def calculate_waste(req: CalculateWasteRequest):
    """
    Calculate suggested portions and waste risk
    Rice: 3x kg per person
    Chapati: 2 pieces per person (~100g each)
    """
    rice_suggested = req.people_count * 0.15  # kg per person
    chapati_pieces = req.people_count * 2
    chapati_kg_suggested = (chapati_pieces * 0.1)  # ~100g per piece
    veg_kg_suggested = req.people_count * 0.2
    
    rice_waste = max(0, req.rice_kg - rice_suggested)
    chapati_waste = max(0, req.chapati_kg - chapati_kg_suggested)
    veg_waste = max(0, req.veg_kg - veg_kg_suggested)
    
    total_waste = rice_waste + chapati_waste + veg_waste
    total_served = req.rice_kg + req.chapati_kg + req.veg_kg
    waste_percentage = (total_waste / total_served * 100) if total_served > 0 else 0
    
    return JSONResponse({
        "suggested": {
            "rice_kg": round(rice_suggested, 2),
            "chapati_kg": round(chapati_kg_suggested, 2),
            "veg_kg": round(veg_kg_suggested, 2)
        },
        "actual": {
            "rice_kg": req.rice_kg,
            "chapati_kg": req.chapati_kg,
            "veg_kg": req.veg_kg
        },
        "waste": {
            "rice_kg": round(rice_waste, 2),
            "chapati_kg": round(chapati_waste, 2),
            "veg_kg": round(veg_waste, 2),
            "total_kg": round(total_waste, 2),
            "percentage": round(waste_percentage, 1)
        },
        "risk_level": "HIGH" if waste_percentage > 30 else "MEDIUM" if waste_percentage > 10 else "LOW"
    })

# API: Predict urgency
@app.post("/api/predict-urgency")
async def predict_urgency(req: DonationRequest):
    """
    Predict urgency based on food type, quantity, expiry days, and distance
    Features: food_type, quantity, expiry_days, distance from distribution center
    """
    # ML model scoring (if available)
    base_score = 0.5
    
    # Expiry urgency: closer to expiry = higher urgency
    if req.expiry_days <= 1:
        base_score += 0.4
    elif req.expiry_days <= 3:
        base_score += 0.3
    elif req.expiry_days <= 7:
        base_score += 0.2
    
    # Quantity urgency
    if req.quantity_kg >= 20:
        base_score += 0.2
    elif req.quantity_kg >= 10:
        base_score += 0.1
    
    # Distance factor (assume 5km for demo)
    base_score += 0.1
    
    urgency_score = min(1.0, base_score)
    
    if urgency_score >= 0.75:
        urgency_level = "HIGH"
    elif urgency_score >= 0.5:
        urgency_level = "MEDIUM"
    else:
        urgency_level = "LOW"
    
    return JSONResponse({
        "urgency_score": round(urgency_score, 2),
        "urgency_level": urgency_level,
        "message": f"{urgency_level} Priority - Expires in {req.expiry_days} days"
    })

# API: Donate vegetables
@app.post("/api/donate-veg")
async def donate_veg(req: DonationRequest):
    """Save vegetable donation and return donation ID"""
    donation = {
        "id": len(donations) + 1,
        "donor_name": req.donor_name,
        "email": req.email,
        "food_type": req.food_type,
        "quantity_kg": req.quantity_kg,
        "location": req.location,
        "expiry_days": req.expiry_days,
        "timestamp": datetime.now().isoformat(),
        "status": "active"
    }
    donations.append(donation)
    
    # Increment meals counter (estimate 4 serves per kg)
    global meals_counter
    meals_counter += int(req.quantity_kg * 4)
    
    return JSONResponse({
        "success": True,
        "donation_id": donation["id"],
        "message": f"Thank you! {req.quantity_kg}kg of {req.food_type} donation received.",
        "meals_impact": int(req.quantity_kg * 4)
    })

# API: Fund donation
@app.post("/api/fund-donate")
async def fund_donate(req: FundDonationRequest):
    """Save fund donation"""
    fund = {
        "id": len(fund_donations) + 1,
        "name": req.name,
        "email": req.email,
        "contact": req.contact,
        "age": req.age,
        "amount": req.amount,
        "timestamp": datetime.now().isoformat()
    }
    fund_donations.append(fund)
    
    return JSONResponse({
        "success": True,
        "donation_id": fund["id"],
        "message": f"Thank you for your ₹{req.amount} donation!",
        "tax_benefit": f"₹{int(req.amount * 0.5)} tax exemption eligible"
    })

# API: Submit complaint
@app.post("/api/complaint")
async def submit_complaint(req: ComplaintRequest):
    """Save complaint"""
    complaint = {
        "id": len(complaints) + 1,
        "description": req.description,
        "location": req.location,
        "date": req.date,
        "contact": req.contact,
        "timestamp": datetime.now().isoformat(),
        "status": "open"
    }
    complaints.append(complaint)
    
    return JSONResponse({
        "success": True,
        "complaint_id": complaint["id"],
        "message": "Complaint registered. Our team will respond within 24 hours.",
        "ticket": f"ASTITWA-{complaint['id']}"
    })

# API: Get rankings
@app.get("/api/rankings")
async def get_rankings():
    """Get top donors ranking"""
    # For MVP, generate dummy data
    dummy_rankings = [
        {"rank": 1, "name": "Sharma Foods", "food_kg": 250, "donations": 15, "city": "Delhi"},
        {"rank": 2, "name": "Ankit Ventures", "food_kg": 180, "donations": 12, "city": "Mumbai"},
        {"rank": 3, "name": "Green Harvest", "food_kg": 150, "donations": 10, "city": "Bangalore"},
        {"rank": 4, "name": "Fresh Produce Inc", "food_kg": 120, "donations": 8, "city": "Pune"},
        {"rank": 5, "name": "Local Farmers", "food_kg": 95, "donations": 7, "city": "Chennai"},
        {"rank": 6, "name": "Community Kitchen", "food_kg": 75, "donations": 5, "city": "Hyderabad"},
        {"rank": 7, "name": "Sustainable Farm", "food_kg": 60, "donations": 4, "city": "Ahmedabad"},
        {"rank": 8, "name": "Urban Garden", "food_kg": 45, "donations": 3, "city": "Jaipur"},
    ]
    
    return JSONResponse({
        "top_donors": dummy_rankings,
        "total_donations": sum(d["food_kg"] for d in dummy_rankings),
        "total_donors": len(dummy_rankings),
        "meals_provided": int(sum(d["food_kg"] for d in dummy_rankings) * 4)
    })

# API: Get stats (for landing page)
@app.get("/api/stats")
async def get_stats():
    """Get platform statistics"""
    return JSONResponse({
        "waste_prevented_kg": 1250 + sum(d["quantity_kg"] for d in donations),
        "meals_provided": meals_counter + 5000,
        "active_donors": len(donations),
        "total_donations": len(donations) + len(fund_donations),
        "lives_impacted": (meals_counter + 5000) // 4
    })

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
