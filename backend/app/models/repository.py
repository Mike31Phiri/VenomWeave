from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .base import Base

class Repository(Base):
    __tablename__ = "repositories"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    name = Column(String, index=True, nullable=False)
    url = Column(String, nullable=False)
    provider = Column(String, default="github")
    owner = Column(String, nullable=False)
    branch = Column(String, default="main")
    
    last_scan_id = Column(Integer, ForeignKey("scans.id", use_alter=True), nullable=True)
    risk_score = Column(Integer, default=0)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", backref="repositories")
    pipelines = relationship("Pipeline", back_populates="repository")
    scans = relationship("Scan", back_populates="repository", primaryjoin="Repository.id==Scan.repository_id")
