from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class ConnectedDevice(BaseModel):
    __tablename__ = "connected_devices"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    terra_user_id = Column(String(255), unique=True, nullable=True)
    provider = Column(String(100), nullable=False)
    device_name = Column(String(200), nullable=True)
    is_active = Column(Boolean, default=True)
    last_sync_at = Column(DateTime(timezone=True), nullable=True)
    auth_token_encrypted = Column(Text, nullable=True)

    user = relationship("User", back_populates="connected_devices")
    sync_logs = relationship("DataSyncLog", back_populates="device", lazy="selectin")

    __table_args__ = (
        UniqueConstraint("user_id", "provider", name="uq_user_provider"),
    )


class DataSyncLog(BaseModel):
    __tablename__ = "data_sync_logs"

    device_id = Column(UUID(as_uuid=True), ForeignKey("connected_devices.id"), nullable=False)
    sync_type = Column(String(50), nullable=False)
    status = Column(String(20), nullable=False)
    records_synced = Column(Integer, default=0)
    error_message = Column(Text, nullable=True)
    started_at = Column(DateTime(timezone=True), nullable=False)
    completed_at = Column(DateTime(timezone=True), nullable=True)

    device = relationship("ConnectedDevice", back_populates="sync_logs")
