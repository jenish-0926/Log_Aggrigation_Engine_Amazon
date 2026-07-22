"""
log_server_simulator.py
-----------------------
Simulates multiple Amazon microservice servers.

Each server listens on its own TCP port. When the log collector
connects, it continuously streams log messages at random intervals.

Run this file first:
    python log_server_simulator.py
"""

import socket
import threading
import random
import time
from datetime import datetime

# Amazon Services (Service Name, Port Number)
SERVICES = [
    ("amazon-orders", 9001),
    ("amazon-payment", 9002),
    ("amazon-inventory", 9003),
]

LOG_LEVELS = ["INFO", "WARNING", "ERROR", "DEBUG"]

# Sample log messages
MESSAGE_TEMPLATES = {

    "INFO": [
        "Order #{id} placed successfully",
        "Payment completed for Order #{id}",
        "Inventory updated for Product #{id}",
        "Package dispatched for Order #{id}",
        "Customer logged in successfully"
    ],

    "WARNING": [
        "Low inventory for Product #{id}",
        "Payment processing taking longer than expected",
        "High traffic detected",
        "Delivery delay for Order #{id}"
    ],

    "ERROR": [
        "Payment failed for Order #{id}",
        "Database connection timeout",
        "Order #{id} could not be processed",
        "Inventory update failed for Product #{id}",
        "Authentication failed for customer"
    ],

    "DEBUG": [
        "Cache miss for Product #{id}",
        "Retrying database operation",
        "Session token refreshed",
        "Background sync completed"
    ]
}


def build_log(service):

    level = random.choice(LOG_LEVELS)

    number = random.randint(1000, 9999)

    message = random.choice(MESSAGE_TEMPLATES[level]).format(id=number)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return f"{timestamp} | {level} | {service} | {message}\n"


def handle_client(connection, service):

    print(f"[{service}] Collector Connected")

    try:

        while True:

            log = build_log(service)

            connection.sendall(log.encode("utf-8"))

            time.sleep(random.uniform(0.05, 0.40))

            # Send invalid log occasionally
            if random.random() < 0.05:
                connection.sendall(b"INVALID_LOG_ENTRY\n")

    except (BrokenPipeError, ConnectionResetError):

        print(f"[{service}] Collector Disconnected")

    finally:

        connection.close()


def run_service(service, port):

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind(("127.0.0.1", port))

    server.listen(1)

    print(f"{service} listening on Port {port}")

    while True:

        connection, address = server.accept()

        threading.Thread(
            target=handle_client,
            args=(connection, service),
            daemon=True
        ).start()


def main():

    for service, port in SERVICES:

        threading.Thread(
            target=run_service,
            args=(service, port),
            daemon=True
        ).start()

    print("\nAmazon Log Server Simulator Started")
    print("Press Ctrl + C to Stop\n")

    try:

        while True:
            time.sleep(1)

    except KeyboardInterrupt:

        print("\nStopping Simulator...")


if __name__ == "__main__":
    main()