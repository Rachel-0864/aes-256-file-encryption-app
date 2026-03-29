from crypto_core.encryptor import AES256Encryptor

AES256Encryptor.encrypt_file("sample.txt", "encrypted.bin", "1234")
AES256Encryptor.decrypt_file("encrypted.bin", "decrypted.txt", "1234")