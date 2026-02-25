from datetime import (
    datetime,
)
from typing import (
    Annotated,
    Any
)
from sqlalchemy import String, ForeignKey, DateTime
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
    secret: Mapped[str] = mapped_column(nullable=False)
    notification_address: Mapped[str] = mapped_column(ForeignKey("notificator.id"))

    user: Mapped["User"] = relationship(back_populates="webhooks")

class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id: Mapped[pk]
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    token_hash: Mapped[str] = mapped_column(unique=True, nullable=False)
    revoked: Mapped[bool] = mapped_column(default=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))

class Task(Base):
    __tablename__ = "task"

    id: Mapped[pk]
    status: Mapped[TaskStatus] = mapped_column(nullable=False, default=TaskStatus.PENDING)
    kind: Mapped[TaskKind] = mapped_column(nullable=False)
    payload: Mapped[dict[str, Any]] = mapped_column(nullable=False)

class Notificator(Base):
    __tablename__ = "notificator"

    id: Mapped[pk]
    kind: Mapped[NotificatorKind] = mapped_column(nullable=False)
    meta: Mapped[dict[str, Any]] = mapped_column(nullable=True)
    
    user: Mapped["User"] = relationship(back_populates="notificators")
    