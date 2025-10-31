from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
import os, time, secrets
from datetime import datetime, timedelta
from typing import Dict
from jose import jwt
from models import User
from sqlmodel import Session, select, create_engine
from dotenv import load_dotenv
from auth_twilio import send_otp_via_twilio

load_dotenv = lambda: None
try:
    from dotenv import load_dotenv as _load
    _load()
except:
    pass

JWT_SECRET = os.getenv('JWT_SECRET', 'secret')
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./app.db')
engine = create_engine(DATABASE_URL, echo=False)

router = APIRouter()

otps: Dict[str, Dict] = {}

class OTPRequest(BaseModel):
    phone: str

class OTPVerify(BaseModel):
    phone: str
    code: str

def create_access_token(data: dict, expires_delta: int = 3600):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(seconds=expires_delta)
    to_encode.update({'exp': expire})
    encoded = jwt.encode(to_encode, JWT_SECRET, algorithm='HS256')
    return encoded

@router.post('/request_otp')
def request_otp(payload: OTPRequest):
    phone = payload.phone
    code = str(secrets.randbelow(900000) + 100000)
    otps[phone] = {'code': code, 'created': time.time()}
    sent = send_otp_via_twilio(phone, code)
    return {'ok': True, 'sent': sent, 'message': 'OTP sent (check logs or SMS).'}

@router.post('/verify_otp')
def verify_otp(payload: OTPVerify):
    entry = otps.get(payload.phone)
    if not entry or entry.get('code') != payload.code:
        raise HTTPException(status_code=400, detail='Invalid OTP')
    # create/get user
    with Session(engine) as session:
        res = session.exec(select(User).where(User.phone == payload.phone)).first()
        if not res:
            user = User(phone=payload.phone)
            session.add(user)
            session.commit()
            session.refresh(user)
        else:
            user = res
    token = create_access_token({'sub': user.phone})
    otps.pop(payload.phone, None)
    return {'access_token': token, 'token_type': 'bearer'}

# simple token dependency (used by routers if needed)
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
security = HTTPBearer()

def get_current_user(creds: HTTPAuthorizationCredentials = Depends(security)):
    token = creds.credentials
    try:
        data = jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
        phone = data.get('sub')
        with Session(engine) as session:
            res = session.exec(select(User).where(User.phone == phone)).first()
            if not res:
                raise HTTPException(status_code=401, detail='User not found')
            return {'phone': phone}
    except Exception as e:
        raise HTTPException(status_code=401, detail='Invalid token')
