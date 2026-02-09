import socket
from dh_utils import *

HOST = "127.0.0.1"
PORT = 9000   # Alice connects to Mallory

p, g = get_dh_parameters()

# Alice's Diffie–Hellman keys
alice_private = generate_private_key(p)
alice_public = generate_public_key(g, alice_private, p)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Send Alice public key
client.send(str(alice_public).encode())
print("[Alice] Sent public key:", alice_public)

# Receive public key (actually from Mallory)
received_public = int(client.recv(1024).decode())
print("[Alice] Received public key:", received_public)

# Compute shared secret
shared_key = generate_shared_secret(received_public, alice_private, p)
print("[Alice] Shared secret:", shared_key)

# Send encrypted message (simulated)
message = "Hello Bob, this is a secret message"
client.send(message.encode())
print("[Alice] Sent message:", message)

client.close()
