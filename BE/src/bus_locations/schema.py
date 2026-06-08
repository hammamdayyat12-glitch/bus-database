from sqlalchemy import ForeignKey, Table, Column, DateTime, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import Double
from src.database.execution import db_client

bus_location = Table(
    "bus_location",
    db_client.metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, default=db_client.new_uuid),
    Column("bus_id", UUID(as_uuid=True), ForeignKey("buses.id")),
    Column("trip_id", UUID(as_uuid=True), ForeignKey("trips.id")),
    Column("latitude", Double, nullable=True),
    Column("longitude", Double, nullable=True),
    Column("current_time", DateTime, nullable=True),
    Column("is_deleted", Boolean, default=False),
    Column("created_at", DateTime, nullable=False, **db_client.default_now),
    Column("updated_at", DateTime, nullable=False, onupdate=db_client.now, **db_client.default_now),
    Column("deleted_at", DateTime, nullable=True),
)