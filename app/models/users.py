import uuid

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column , relationship

from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )

    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
        index=True,
    )

    full_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    organization_memberships = relationship(
    "OrganizationUser",
    back_populates="user",
    )

    uploaded_documents = relationship(
    "Document",
    back_populates="user")