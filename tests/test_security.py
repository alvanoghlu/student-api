from security import hash_password, verify_password

password = "StrongPass123"

hash1 = hash_password(password)
hash2 = hash_password(password)

print("Original password:", password)
print("Hash 1:", hash1)
print("Hash 2:", hash2)

print("Hashes are different:", hash1 != hash2)
print("Verify hash 1:", verify_password(password, hash1))
print("Verify hash 2:", verify_password(password, hash2))
print("Wrong password:", verify_password("WrongPass123", hash1))
