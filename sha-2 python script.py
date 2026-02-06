import hashlib

# Function to hash data using SHA-256
def hash_data(data):
    # Create a sha256 hash object
    sha256_hash = hashlib.sha256()
    
    # Update the hash object with the data (encode it to bytes)
    sha256_hash.update(data.encode('utf-8'))
    
    # Return the hexadecimal digest of the hash
    return sha256_hash.hexdigest()

# Example usage
if __name__ == "__main__":
    data = input("Enter data to hash: ")
    hashed_data = hash_data(data)
    print(f"SHA-256 hash of the input data: {hashed_data}")
