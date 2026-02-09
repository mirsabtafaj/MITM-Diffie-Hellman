import socket
from dh_utils import *

HOST = "127.0.0.1"
PORT = 9001   # Bob listens here

p, g = get_dh_parameters()

# Bob's Diffie–Hellman keys
bob_private = generate_private_key(p)
bob_public = generate_public_key(g, bob_private, p)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("[Bob] Waiting for connection...")
conn, addr = server.accept()
print("[Bob] Connected")

# Receive public key (actually from Mallory)
received_public = int(conn.recv(1024).decode())
print("[Bob] Received public key:", received_public)

# Send Bob's public key
conn.send(str(bob_public).encode())
print("[Bob] Sent public key:", bob_public)

# Compute shared secret
shared_key = generate_shared_secret(received_public, bob_private, p)
print("[Bob] Shared secret:", shared_key)

# Receive message
message = conn.recv(1024).decode()
print("[Bob] Received message:", message)

conn.close()
server.close()
