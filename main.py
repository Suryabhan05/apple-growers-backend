from fastapi import FastAPI, Depends
from sqlmodel import create_engine
from models import init_db
from auth import router as auth_router
from routers import buyers_router, reviews_router
import os

DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./app.db')
engine = create_engine(DATABASE_URL, echo=False)
init_db(engine)

app = FastAPI(title='Apple Growers Backend (Twilio-enabled)')

app.include_router(auth_router, prefix='/auth')
app.include_router(buyers_router, prefix='/buyers')
app.include_router(reviews_router, prefix='/reviews')

@app.get('/')
def root():
    return {'ok': True, 'message': 'Apple Growers Backend'}
