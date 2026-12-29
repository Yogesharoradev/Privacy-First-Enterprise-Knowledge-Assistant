import uuid
from app.db.base import Base
from sqlalchemy import ForeignKey, String , Index
from sqlalchemy.orm import Mapped, mapped_column  , relationship
from sqlalchemy import UniqueConstraint



class OrganizationUser(Base):
    __tablename__ = "organization_users"

    __table_args__ = (
    UniqueConstraint(
        "user_id",
        "organization_id",
        name="uq_user_organization",
    ),
    Index(
    "ix_organization_users_org_status",
    "organization_id",
    "status",
    )
)

    id : Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id : Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    organization_id : Mapped[uuid.UUID] = mapped_column(ForeignKey("organizations.id"), nullable=False)
    role : Mapped[str] = mapped_column(String(50), nullable=False)
    status : Mapped[str] = mapped_column(String(20), nullable=False)

    user = relationship(
        "User",
        back_populates="organization_memberships",
    )

    organization = relationship(
        "Organization",
        back_populates="memberships",
    )
