from sqlalchemy import ForeignKey, Table, Column, DateTime, Text, Boolean
from sqlalchemy.dialects.postgresql import UUID
from src.database.execution import db_client

trips = Table(
    "trips",
    db_client.metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, default=db_client.new_uuid),
    Column("route_id", UUID(as_uuid=True), ForeignKey("routes.id")),
    Column("driver_id", UUID(as_uuid=True), ForeignKey("driver.id")),
    Column("bus_id", UUID(as_uuid=True), ForeignKey("buses.id")),
    Column("start_time", DateTime, nullable=True),
    Column("end_time", DateTime, nullable=True),
    Column("status", Text, nullable=True),
    Column("is_deleted", Boolean, default=False),
    Column("created_at", DateTime, nullable=False, **db_client.default_now),
    Column("updated_at", DateTime, nullable=False, onupdate=db_client.now, **db_client.default_now),
    Column("deleted_at", DateTime, nullable=True),
)