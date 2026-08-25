from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .base import Base

class Finding(Base):
    __tablename__ = "findings"

    id = Column(Integer, primary_key=True, index=True)
    scan_id = Column(Integer, ForeignKey("scans.id"))
    severity = Column(String, index=True) # LOW, MEDIUM, HIGH, CRITICAL
    category = Column(String)
    title = Column(String)
    description = Column(Text)
    evidence = Column(Text)
    file = Column(String, nullable=True)
    line_number = Column(Integer, nullable=True)
    recommendation = Column(Text)
    confidence = Column(String) # LOW, MEDIUM, HIGH

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    scan = relationship("Scan", back_populates="findings")
