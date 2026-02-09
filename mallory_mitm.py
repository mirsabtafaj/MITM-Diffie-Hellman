import socket
from dh_utils import *

HOST = "127.0.0.1"
ALICE_PORT = 9000
BOB_PORT = 9001

p, g = get_dh_parameters()

# Mallory creates TWO key pairs
mallory_private_alice = generate_private_key(p)
mallory_public_alice = generate_public_key(g, mallory_private_alice, p)

mallory_private_bob = generate_private_key(p)
mallory_public_bob = generate_public_key(g, mallory_private_bob, p)

# Listen for Alice
listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
listener.bind((HOST, ALICE_PORT))
listener.listen(1)

print("[Mallory] Waiting for Alice...")
alice_conn, _ = listener.accept()
print("[Mallory] Alice connected")

# Receive Alice public key
alice_public = int(alice_conn.recv(1024).decode())
print("[Mallory] Intercepted Alice public key:", alice_public)

# Connect to Bob
bob_conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
bob_conn.connect((HOST, BOB_PORT))
print("[Mallory] Connected to Bob")

# Send Mallory's fake public key to Bob
bob_conn.send(str(mallory_public_bob).encode())
print("[Mallory] Sent fake public key to Bob:", mallory_public_bob)

# Receive Bob's public key
bob_public = int(bob_conn.recv(1024).decode())
print("[Mallory] Intercepted Bob public key:", bob_public)

# Send Mallory's fake public key to Alice
alice_conn.send(str(mallory_public_alice).encode())
print("[Mallory] Sent fake public key to Alice:", mallory_public_alice)

# Compute shared secrets
shared_with_alice = generate_shared_secret(alice_public, mallory_private_alice, p)
shared_with_bob = generate_shared_secret(bob_public, mallory_private_bob, p)

print("[Mallory] Shared key with Alice:", shared_with_alice)
print("[Mallory] Shared key with Bob:", shared_with_bob)

# Intercept message
message = alice_conn.recv(1024).decode()
print("[Mallory] Intercepted message:", message)

# Forward message to Bob
bob_conn.send(message.encode())
print("[Mallory] Forwarded message to Bob")

alice_conn.close()
bob_conn.close()
listener.close()
