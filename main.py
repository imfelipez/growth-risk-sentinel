from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, EmailStr
import time

app = FastAPI(title="Growth Risk Sentinel", version="1.0.0")

# Simulação de base de dados para bloqueio de IPs
IP_HISTORY = {}

class SignupRequest(BaseModel):
    email: EmailStr
    device_id: str

@app.post("/assess-signup")
async def analyze_signup(data: SignupRequest, request: Request):
    client_ip = request.client.host
    current_time = time.time()
    
    # Lógica de "Crisis Solver": Bloqueia se houver mais de 3 tentativas por hora
    history = IP_HISTORY.get(client_ip, [])
    valid_attempts = [t for t in history if current_time - t < 3600]
    
    if len(valid_attempts) >= 3:
        raise HTTPException(status_code=429, detail="Security Block: High velocity detected.")

    IP_HISTORY[client_ip] = valid_attempts + [current_time]
    return {"status": "APPROVED", "message": "Risk assessment cleared."}
