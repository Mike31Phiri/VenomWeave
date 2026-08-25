from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .base import Base

class Scan(Base):
    __tablename__ = "scans"

    id = Column(Integer, primary_key=True, index=True)
    repository_id = Column(Integer, ForeignKey("repositories.id"))
    status = Column(String, default="QUEUED", index=True) # QUEUED, RUNNING, COMPLETED, FAILED
    risk_score = Column(Integer, default=0)
    risk_level = Column(String, nullable=True) # LOW, MEDIUM, HIGH, CRITICAL

    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)

    repository = relationship("Repository", back_populates="scans", foreign_keys=[repository_id])
    findings = relationship("Finding", back_populates="scan")
    dependencies = relationship("Dependency", back_populates="scan")
