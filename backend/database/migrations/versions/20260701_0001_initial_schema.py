"""initial schema

Revision ID: 20260701_0001
Revises:
Create Date: 2026-07-01
"""

from alembic import op
import sqlalchemy as sa

revision = "20260701_0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("email", sa.String(255), nullable=False, unique=True),
        sa.Column("full_name", sa.String(255), nullable=False),
        sa.Column("hashed_password", sa.String(255), nullable=False),
        sa.Column("role", sa.String(32), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("refresh_token_hash", sa.String(255)),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_users_email", "users", ["email"])
    op.create_table(
        "packets",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("timestamp", sa.DateTime(), nullable=False),
        sa.Column("source_ip", sa.String(64), nullable=False),
        sa.Column("destination_ip", sa.String(64), nullable=False),
        sa.Column("source_port", sa.Integer()),
        sa.Column("destination_port", sa.Integer()),
        sa.Column("protocol", sa.String(32), nullable=False),
        sa.Column("ttl", sa.Integer()),
        sa.Column("tcp_flags", sa.String(32)),
        sa.Column("packet_length", sa.Integer(), nullable=False),
        sa.Column("payload_size", sa.Integer(), nullable=False),
        sa.Column("interface", sa.String(128)),
        sa.Column("flow_id", sa.String(255)),
        sa.Column("flow_duration", sa.Float()),
        sa.Column("bytes_per_flow", sa.Integer()),
        sa.Column("packets_per_flow", sa.Integer()),
        sa.Column("window_size", sa.Integer()),
        sa.Column("metadata_json", sa.JSON()),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_packets_timestamp", "packets", ["timestamp"])
    op.create_index("ix_packets_source_ip", "packets", ["source_ip"])
    op.create_index("ix_packets_destination_ip", "packets", ["destination_ip"])
    op.create_table(
        "alerts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("title", sa.String(255), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("severity", sa.String(32), nullable=False),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("source", sa.String(64), nullable=False),
        sa.Column("rule_name", sa.String(128)),
        sa.Column("source_ip", sa.String(64)),
        sa.Column("destination_ip", sa.String(64)),
        sa.Column("is_read", sa.Boolean(), nullable=False),
        sa.Column("acknowledged_by", sa.Integer(), sa.ForeignKey("users.id")),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )
    op.create_table("predictions", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("packet_id", sa.Integer()), sa.Column("model_name", sa.String(128), nullable=False), sa.Column("model_version", sa.String(64), nullable=False), sa.Column("label", sa.String(128), nullable=False), sa.Column("confidence", sa.Float(), nullable=False), sa.Column("features", sa.JSON(), nullable=False), sa.Column("created_at", sa.DateTime(), nullable=False), sa.Column("updated_at", sa.DateTime(), nullable=False))
    op.create_table("traffic_statistics", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("window_start", sa.DateTime(), nullable=False), sa.Column("window_end", sa.DateTime(), nullable=False), sa.Column("packets_per_second", sa.Float(), nullable=False), sa.Column("bandwidth_bps", sa.Float(), nullable=False), sa.Column("average_packet_size", sa.Float(), nullable=False), sa.Column("active_connections", sa.Integer(), nullable=False), sa.Column("top_sources", sa.JSON(), nullable=False), sa.Column("top_destinations", sa.JSON(), nullable=False), sa.Column("top_protocols", sa.JSON(), nullable=False), sa.Column("top_ports", sa.JSON(), nullable=False), sa.Column("timeline", sa.JSON(), nullable=False), sa.Column("created_at", sa.DateTime(), nullable=False), sa.Column("updated_at", sa.DateTime(), nullable=False))
    op.create_table("network_interfaces", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("name", sa.String(128), nullable=False, unique=True), sa.Column("display_name", sa.String(255), nullable=False), sa.Column("mac_address", sa.String(64)), sa.Column("ip_address", sa.String(64)), sa.Column("is_active", sa.Boolean(), nullable=False), sa.Column("is_selected", sa.Boolean(), nullable=False), sa.Column("created_at", sa.DateTime(), nullable=False), sa.Column("updated_at", sa.DateTime(), nullable=False))
    op.create_table("system_settings", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("key", sa.String(128), nullable=False, unique=True), sa.Column("value", sa.JSON(), nullable=False), sa.Column("description", sa.String(255)), sa.Column("created_at", sa.DateTime(), nullable=False), sa.Column("updated_at", sa.DateTime(), nullable=False))


def downgrade() -> None:
    for table in ["system_settings", "network_interfaces", "traffic_statistics", "predictions", "alerts", "packets", "users"]:
        op.drop_table(table)
