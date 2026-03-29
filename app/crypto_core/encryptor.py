from Crypto.Cipher import AES
from .utils import derive_key, generate_salt

class AES256Encryptor:

    @staticmethod
    def encrypt_file(input_file, output_file, password):
        salt = generate_salt()
        key = derive_key(password, salt)

        cipher = AES.new(key, AES.MODE_GCM)
        nonce = cipher.nonce

        with open(input_file, "rb") as f:
            data = f.read()

        ciphertext, tag = cipher.encrypt_and_digest(data)

        with open(output_file, "wb") as f:
            f.write(salt + nonce + tag + ciphertext)

        print("File encrypted successfully!")

    @staticmethod
    def decrypt_file(input_file, output_file, password):
        with open(input_file, "rb") as f:
            file_data = f.read()

        salt = file_data[:16]
        nonce = file_data[16:32]
        tag = file_data[32:48]
        ciphertext = file_data[48:]

        key = derive_key(password, salt)

        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

        try:
            decrypted = cipher.decrypt_and_verify(ciphertext, tag)
        except:
            print("Wrong password or corrupted file!")
            return

        with open(output_file, "wb") as f:
            f.write(decrypted)

        print("File decrypted successfully!")