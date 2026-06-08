from sqlalchemy import Table, Column, Text, DateTime, Boolean
from sqlalchemy.dialects.postgresql import UUID
from src.database.execution import db_client

routes = Table(
    "routes",
    db_client.metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, default=db_client.new_uuid),
    Column("name", Text),
    Column("description", Text),
    Column("is_active", Boolean, default=True),
    Column("is_deleted", Boolean, default=False),
    Column("created_at", DateTime, nullable=False, **db_client.default_now),
    Column("updated_at", DateTime, nullable=False, onupdate=db_client.now, **db_client.default_now),
    Column("deleted_at", DateTime, nullable=True),
)