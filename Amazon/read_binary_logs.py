"""
read_binary_logs.py
--------------------
Reads one Amazon binary partition file (.bin) and converts it into
human-readable log records.

Usage:
    python read_binary_logs.py partitions/amazon-orders_ERROR.bin
"""

import struct
import sys

# Log level encoding
LEVEL_CODE = {
    "DEBUG": 0,
    "INFO": 1,
    "WARNING": 2,
    "ERROR": 3
}

CODE_LEVEL = {v: k for k, v in LEVEL_CODE.items()}


def read_records(filepath):
    with open(filepath, "rb") as f:
        data = f.read()

    offset = 0
    records = []

    while offset < len(data):

        # Read record length (4 bytes)
        (record_length,) = struct.unpack_from("!I", data, offset)
        offset += 4

        # Extract one record
        record = data[offset:offset + record_length]
        offset += record_length

        # Timestamp (19 bytes), Level (1 byte), Service Length (2 bytes)
        timestamp_bytes, level_code, service_length = struct.unpack_from(
            "!19sBH", record, 0
        )

        pos = 22

        # Service Name
        service = record[pos:pos + service_length].decode("utf-8")
        pos += service_length

        # Message Length
        (message_length,) = struct.unpack_from("!H", record, pos)
        pos += 2

        # Message
        message = record[pos:pos + message_length].decode("utf-8")

        records.append({
            "timestamp": timestamp_bytes.decode("ascii").strip(),
            "level": CODE_LEVEL[level_code],
            "service": service,
            "message": message
        })

    return records


def main():

    if len(sys.argv) != 2:
        print("Usage:")
        print("python read_binary_logs.py <partition-file>")
        sys.exit(1)

    filename = sys.argv[1]

    logs = read_records(filename)

    print("=" * 70)
    print(" AMAZON BINARY LOG READER")
    print("=" * 70)
    print(f"File : {filename}")
    print(f"Total Records : {len(logs)}")
    print("=" * 70)

    for log in logs:
        print(
            f"{log['timestamp']} | "
            f"{log['level']:<7} | "
            f"{log['service']:<20} | "
            f"{log['message']}"
        )


if __name__ == "__main__":
    main()