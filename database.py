import sqlite3
from typing import Any

DB_PATH = "campus_devices.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS devices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                device_name TEXT NOT NULL,
                device_type TEXT NOT NULL,
                building_floor INTEGER NOT NULL,
                location TEXT NOT NULL,
                ip_address TEXT NOT NULL,
                is_online INTEGER NOT NULL,
                last_checked TEXT NOT NULL
            )
            """
        )
        conn.commit()


def _row_to_dict(row: sqlite3.Row) -> dict[str, Any]:
    data = dict(row)
    data["is_online"] = bool(data["is_online"])
    return data


def create_device(payload: dict[str, Any]) -> dict[str, Any]:
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO devices (
                device_name, device_type, building_floor,
                location, ip_address, is_online, last_checked
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                payload["device_name"],
                payload["device_type"],
                payload["building_floor"],
                payload["location"],
                payload["ip_address"],
                int(payload["is_online"]),
                payload["last_checked"].isoformat(),
            ),
        )
        conn.commit()
        row = conn.execute(
            "SELECT * FROM devices WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
    return _row_to_dict(row)


def get_all_devices() -> list[dict[str, Any]]:
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM devices ORDER BY id").fetchall()
    return [_row_to_dict(row) for row in rows]


def get_device_by_id(device_id: int) -> dict[str, Any] | None:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM devices WHERE id = ?", (device_id,)
        ).fetchone()
    return _row_to_dict(row) if row else None


def delete_device(device_id: int) -> bool:
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM devices WHERE id = ?", (device_id,)
        )
        conn.commit()
        return cursor.rowcount > 0
