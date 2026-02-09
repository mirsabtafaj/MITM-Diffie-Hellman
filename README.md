# MITM Attack on Diffie–Hellman (Python)

This project demonstrates a Man-in-the-Middle (MITM) attack on an unauthenticated
Diffie–Hellman key exchange using Python TCP sockets.

## Files
- dh_utils.py — Diffie–Hellman helper functions
- bob_server.py — Bob (server)
- mallory_mitm.py — Mallory (MITM attacker)
- alice_client.py — Alice (client)

## How to Run (Order Matters)

Open **three terminals** and run:

### Terminal 1
python bob_server.py

### Terminal 2
python mallory_mitm.py

### Terminal 3
python alice_client.py

## Expected Result
- Alice and Bob do NOT share the same key
- Mallory shares a key with both
- Mallory intercepts the message
