import socket

print("Network anomaly test started")

for _ in range(10):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.1)

    try:
        sock.connect(("127.0.0.1", 1))
    except (ConnectionRefusedError, TimeoutError, OSError):
        pass
    finally:
        sock.close()

print("Network anomaly test completed")
