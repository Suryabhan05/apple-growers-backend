from sqlmodel import SQLModel, Field, Session, create_engine, select
from typing import Optional
from datetime import datetime

class Buyer(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    region: Optional[str] = None
    contact_phone: Optional[str] = None
    price_per_box: Optional[float] = 0.0
    payment_timeline_days: Optional[int] = None
    average_rating: Optional[float] = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Review(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    buyer_id: int
    grower_phone: Optional[str] = None
    rating: int
    comment: Optional[str] = None
    created_at: Optional[datetime] = None

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    phone: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

def init_db(engine):
    SQLModel.metadata.create_all(engine)
    # seed sample buyers if empty
    with Session(engine) as session:
        res = session.exec(select(Buyer)).all()
        if not res:
            b1 = Buyer(name='XYZ Traders', region='Himachal', contact_phone='+911234567890', price_per_box=1200, payment_timeline_days=5, average_rating=4.6)
            b2 = Buyer(name='ABC Exporters', region='Jammu', contact_phone='+919876543210', price_per_box=1100, payment_timeline_days=9, average_rating=4.0)
            session.add_all([b1,b2])
            session.commit()
