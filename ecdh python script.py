from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import os

# Generate a private key for each party
def generate_private_key():
    return ec.generate_private_key(ec.SECP256R1())

# Generate the public key from the private key
def generate_public_key(private_key):
    return private_key.public_key()

# Perform ECDH to generate the shared secret
def generate_shared_secret(private_key, peer_public_key):
    # Perform ECDH key exchange to derive a shared secret
    shared_secret = private_key.exchange(ec.ECDH(), peer_public_key)
    
    # Use the shared secret directly (without PBKDF2) for testing
    return shared_secret

# Example usage
if __name__ == "__main__":
    # Party A generates its private and public keys
    private_key_a = generate_private_key()
    print("a's private key is: ",private_key_a)
    public_key_a = generate_public_key(private_key_a)
    print("a's public key is: ",public_key_a)

    # Party B generates its private and public keys
    private_key_b = generate_private_key()
    print("b's private key is: ",private_key_b)
    public_key_b = generate_public_key(private_key_b)
    print("b's public key is: ",public_key_b)

    # Party A and B exchange public keys, and generate a shared secret
    shared_secret_a = generate_shared_secret(private_key_a, public_key_b)
    shared_secret_b = generate_shared_secret(private_key_b, public_key_a)

    # Both parties should have the same shared secret
    print(f"Shared secret (Party A): {shared_secret_a.hex()}")
    print(f"Shared secret (Party B): {shared_secret_b.hex()}")

    # Check if both parties have the same shared secret
    assert shared_secret_a == shared_secret_b, "Shared secrets do not match!"
    print("ECDH key exchange successful, shared secrets match.")
