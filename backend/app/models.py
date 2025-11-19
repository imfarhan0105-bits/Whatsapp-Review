
from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, func
from .db import Base

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    contact_number = Column(String, nullable=False)
    user_name = Column(String, nullable=True)
    product_name = Column(String, nullable=True)
    product_review = Column(Text, nullable=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
