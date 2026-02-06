from phe import paillier

# Step 1: Generate Paillier Key Pair
public_key, private_key = paillier.generate_paillier_keypair()

# Step 2: Encrypt Two Numbers
num1 = 15
num2 = 25

encrypted_num1 = public_key.encrypt(num1)
encrypted_num2 = public_key.encrypt(num2)

print("Encrypted Number 1:", encrypted_num1.ciphertext)
print("Encrypted Number 2:", encrypted_num2.ciphertext)

# Step 3: Homomorphic Addition (E(a) + E(b) = E(a + b))
encrypted_sum = encrypted_num1 + encrypted_num2
decrypted_sum = private_key.decrypt(encrypted_sum)
print("Decrypted Sum:", decrypted_sum)  # Should print 40 (15 + 25)

# Step 4: Homomorphic Scalar Multiplication (E(a) * c = E(a * c))
scalar = 4
encrypted_scaled = encrypted_num1 * scalar
decrypted_scaled = private_key.decrypt(encrypted_scaled)
print("Decrypted Scaled Value:", decrypted_scaled)  # Should print 60 (15 * 4)

# Step 5: Demonstrating Malleability (Unauthorized Modification)
unauthorized_change = encrypted_num1 + public_key.encrypt(100)
tampered_result = private_key.decrypt(unauthorized_change)
print("Tampered Decryption:", tampered_result)  # Should print 115 (15 + 100)
