from fastapi import FastAPI, Depends, HTTPException,Header
from fastapi.security import OAuth2PasswordRequestForm
from dotenv import load_dotenv
import os
import requests
from app.schemas import PredictRequest, PredictResponse
from fastapi.middleware.cors import CORSMiddleware
# imports internes
from app.auth import create_access_token, verify_token,fake_users



load_dotenv()

API_URL = os.getenv("API_URL")
HF_TOKEN = os.getenv("HF_TOKEN")

if not HF_TOKEN:
    raise ValueError("HF_TOKEN is missing in .env")

headers = {"Authorization": f"Bearer {HF_TOKEN}"}

def query(payload):
    response = requests.post(API_URL, headers=headers, json=payload)
    response.raise_for_status()
    return response.json()
app = FastAPI()

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
     "http://localhost:3000",
    "http://172.26.112.1:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    username = form_data.username
    password = form_data.password
    if not username or not password:
        raise HTTPException(status_code=401, detail="Identifiants incorrects")
    
    token = create_access_token(username,password)
    return {"access_token": token, "token_type": "bearer"}

# ----------------------------
# Predict endpoint (protected)
# ----------------------------
@app.post("/predict", response_model=PredictResponse)
def predict(data: PredictRequest ,authorisation:str=Header()):
    verify_token(authorisation)
    result = query({"inputs": data.text})
    
        
    scores = result[0] if isinstance(result[0], list) else result
    best = max(scores, key=lambda x: x["score"])
    
    return {
        "text": data.text,
        "huggingface_raw":[best]   # seulement le meilleur résultat
    }