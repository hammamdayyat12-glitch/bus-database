from sqlalchemy import Table, Column, Text, DateTime, Integer, VARCHAR
from sqlalchemy.dialects.postgresql import UUID
from src.database.execution import db_client

buses = Table(
    "buses",
    db_client.metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, default=db_client.new_uuid),
    Column("bus_number", VARCHAR, nullable=False),
    Column("capacity", Integer, nullable=True),
    Column("status", VARCHAR, nullable=True),
    Column("created_at", DateTime, nullable=False, **db_client.default_now),
    Column("updated_at", DateTime, nullable=False, onupdate=db_client.now, **db_client.default_now),
)