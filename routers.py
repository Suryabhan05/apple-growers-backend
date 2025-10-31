from fastapi import APIRouter, HTTPException, Body
from sqlmodel import Session, select, create_engine
from models import Buyer, Review
import os
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./app.db')
engine = create_engine(DATABASE_URL, echo=False)

buyers_router = APIRouter()
reviews_router = APIRouter()

devices = []

@buyers_router.get('/')
def list_buyers(q: str = None):
    with Session(engine) as session:
        stmt = select(Buyer)
        if q:
            stmt = stmt.where(Buyer.name.contains(q))
        return session.exec(stmt).all()

@buyers_router.post('/devices/register')
def register_device(payload: dict = Body(...)):
    phone = payload.get('phone')
    token = payload.get('token')
    if not (phone and token):
        raise HTTPException(status_code=400, detail='phone and token required')
    found = next((d for d in devices if d.get('phone')==phone), None)
    if found:
        found['token'] = token
    else:
        devices.append({'phone': phone, 'token': token})
    return {'ok': True}

@reviews_router.get('/buyer/{buyer_id}')
def list_reviews(buyer_id: int):
    with Session(engine) as session:
        stmt = select(Review).where(Review.buyer_id == buyer_id)
        return session.exec(stmt).all()

@reviews_router.post('/buyer/{buyer_id}')
def create_review(buyer_id: int, r: Review):
    with Session(engine) as session:
        if not session.get(Buyer, buyer_id):
            raise HTTPException(status_code=404, detail='Buyer not found')
        r.buyer_id = buyer_id
        session.add(r)
        session.commit()
        session.refresh(r)
        stmt = select(Review).where(Review.buyer_id == buyer_id)
        reviews = session.exec(stmt).all()
        if reviews:
            avg = sum([rv.rating for rv in reviews]) / len(reviews)
            buyer = session.get(Buyer, buyer_id)
            buyer.average_rating = avg
            session.add(buyer)
            session.commit()
        return r
