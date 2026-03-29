import argparse
from crypto_core.encryptor import AES256Encryptor

parser = argparse.ArgumentParser()

parser.add_argument("mode", choices=["encrypt", "decrypt"])
parser.add_argument("input")
parser.add_argument("output")
parser.add_argument("password")

args = parser.parse_args()

if args.mode == "encrypt":
    AES256Encryptor.encrypt_file(args.input, args.output, args.password)
else:
    AES256Encryptor.decrypt_file(args.input, args.output, args.password)