import uuid

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column , relationship

from app.db.base import Base


class Organization(Base):
    __tablename__ = "organizations"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
        index=True,
    )

    memberships = relationship(
        "OrganizationUser",
        back_populates="organization",
    )

    documents = relationship(
        "Document",
        back_populates="organization",
    )