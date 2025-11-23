# from fastapi import FastAPI, HTTPException, Depends
# from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
# from pydantic import BaseModel
# import os
# import requests
# from dotenv import load_dotenv
# from datetime import datetime, timedelta
# from jose import jwt, JWTError

# # ----------------------------
# # Load env
# # ----------------------------
# load_dotenv()

# # ----------------------------
# # App
# # ----------------------------
# app = FastAPI(title="Sentiment Analysis API with OAuth")

# # ----------------------------
# # HuggingFace API
# # ----------------------------
# API_URL = "https://router.huggingface.co/hf-inference/models/nlptown/bert-base-multilingual-uncased-sentiment"

# HF_TOKEN = os.getenv("HF_TOKEN")
# if not HF_TOKEN:
#     raise ValueError("HF_TOKEN is missing in .env")

# headers = {"Authorization": f"Bearer {HF_TOKEN}"}

# def query(payload):
#     response = requests.post(API_URL, headers=headers, json=payload)
#     response.raise_for_status()
#     return response.json()

# # ----------------------------
# # OAuth2 / JWT config
# # ----------------------------
# SECRET_KEY = os.getenv("SECRET_KEY", "mysecretkey")
# ALGORITHM = os.getenv("ALGORITHM", "HS256")
# ACCESS_TOKEN_EXPIRE_MINUTES = 60

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# # Simple local users
# fake_users = {"admin": "admin"}

# def create_access_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# def verify_token(token: str = Depends(oauth2_scheme)):
#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         username = payload.get("sub")
#         if username is None:
#             raise HTTPException(status_code=401, detail="Token invalide")
#         return username
#     except JWTError:
#         raise HTTPException(status_code=401, detail="Token invalide ou expiré")

# # ----------------------------
# # Pydantic schemas
# # ----------------------------
# class PredictRequest(BaseModel):
#     text: str

# class PredictResponse(BaseModel):
#     text: str
#     huggingface_raw: list

# # ----------------------------
# # Login endpoint
# # ----------------------------
# @app.post("/login")
# def login(form_data: OAuth2PasswordRequestForm = Depends()):
#     username = form_data.username
#     password = form_data.password
#     if username not in fake_users or fake_users[username] != password:
#         raise HTTPException(status_code=401, detail="Identifiants incorrects")
    
#     token = create_access_token({"sub": username})
#     return {"access_token": token, "token_type": "bearer"}

# # ----------------------------
# # Predict endpoint (protected)
# # ----------------------------
# @app.post("/predict", response_model=PredictResponse)
# def predict(data: PredictRequest, username: str = Depends(verify_token)):
#     result = query({"inputs": data.text})
#     return {"text": data.text, "huggingface_raw": result}
