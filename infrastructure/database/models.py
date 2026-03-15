from datetime import (
    datetime,
)
from typing import (
    Annotated,
    Dict,
    Any
)
from sqlalchemy import String, ForeignKey, DateTime, LargeBinary
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import mapped_column, Mapped, relationship
from infrastructure.database.base import Base
from infrastructure.services.func import Func
from domain.enums import (
    TaskStatus,
    TaskKind,
    NotificatorKind
)

pk = Annotated[str, mapped_column(primary_key=True, default=Func.create_pk)]

class User(Base):
    __tablename__ = "users"

    id: Mapped[pk]
    login: Mapped[str] = mapped_column(String(length=20), nullable=False, unique=True)
    password_hash: Mapped[str] = mapped_column(nullable=False)
    
    notificators: Mapped[list["Notificator"]] = relationship(back_populates="user")
    webhooks: Mapped[list["Webhook"]] = relationship(back_populates="user", cascade="all")

class Webhook(Base):
    __tablename__ = "webhooks"

    id: Mapped[pk]
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    name: Mapped[str] = mapped_column(nullable=False)
    secret_hashed: Mapped[str] = mapped_column(nullable=False)
    notification_id: Mapped[str] = mapped_column(ForeignKey("notificators.id"))

    user: Mapped["User"] = relationship(back_populates="webhooks")

class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id: Mapped[pk]
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    token_hash: Mapped[str] = mapped_column(unique=True, nullable=False)
    revoked: Mapped[bool] = mapped_column(default=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[pk]
    status: Mapped[TaskStatus] = mapped_column(nullable=False, default=TaskStatus.PENDING)
    kind: Mapped[TaskKind] = mapped_column(nullable=False)
    payload: Mapped[Dict[str, Any]] = mapped_column(JSONB, nullable=False)

class WebhookData(Base):
    __tablename__ = "webhook_data"

    id: Mapped[pk]
    headers: Mapped[Dict[str, Any]] = mapped_column(JSONB, nullable=False)
    raw_body: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    parsed_body: Mapped[Dict[str, Any]] = mapped_column(JSONB, nullable=False)

class Notificator(Base):
    __tablename__ = "notificators"

    id: Mapped[pk]
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    kind: Mapped[NotificatorKind] = mapped_column(nullable=False)
    meta: Mapped[Dict[str, Any]] = mapped_column(JSONB, nullable=True)
    
    user: Mapped["User"] = relationship(back_populates="notificators")
