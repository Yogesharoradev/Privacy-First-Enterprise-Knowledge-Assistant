import uuid
from app.db.base import Base
from enum import Enum
from sqlalchemy import String  , ForeignKey  , ForeignKeyConstraint , Enum as SQLAlchemyEnum , Integer, Text, DateTime
from sqlalchemy.orm import mapped_column , Mapped , relationship
from datetime import datetime , timezone


class DocumentStatus(str, Enum):
    UPLOADED = "UPLOADED"
    PROCESSING = "PROCESSING"
    READY = "READY"
    FAILED = "FAILED"
    DELETION_PENDING = "DELETION_PENDING"
    DELETED = "DELETED"

class Document(Base):
    __tablename__ = "documents"

    __table_args__ = (
    ForeignKeyConstraint(
        ["uploaded_by", "organization_id"],
        [
            "organization_users.user_id",
            "organization_users.organization_id",
        ],
        name="fk_document_uploader_organization",
    ),
)

    id : Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    organization_id: Mapped[uuid.UUID] = mapped_column(  ForeignKey("organizations.id"), nullable=False)
    uploaded_by: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    original_filename: Mapped[str] = mapped_column(String(255), nullable=False)
    storage_key : Mapped[str] = mapped_column(String(255), nullable=False)

    status : Mapped[DocumentStatus] = mapped_column(SQLAlchemyEnum(DocumentStatus , name="document_status"), nullable=False, default=DocumentStatus.UPLOADED)
    
    retry_count: Mapped[int] = mapped_column(
    Integer,
    nullable=False,
    default=0,
    )

    last_error: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    processed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True),
    default=lambda: datetime.now(timezone.utc),
    nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    organization = relationship("Organization", back_populates="documents")
    user = relationship("User", back_populates="uploaded_documents")

  