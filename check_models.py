
from sqlalchemy.orm import configure_mappers

from app.db.base import Base

# Import all models so SQLAlchemy registers them
from app.models.organizations import Organization
from app.models.users import User
from app.models.organization_users import OrganizationUser
from app.models.documents import Document
from app.models.document_chunk import DocumentChunk


configure_mappers()

print(Base.metadata.tables.keys())
