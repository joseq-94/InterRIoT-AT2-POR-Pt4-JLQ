from app.encrypt import Encryptor
from app.decrypt import Decryptor

key = "my-key-Jose"

# we have to encrypy the file

class FileAdapter:
    def __init__(self, filename):
        self.filename = filename

    def read_data(self):
        with open(self.filename, "rb") as file:
            return file.read()

# we have to encrypy the file
def encrypted_file(input_filename, output_filename, key):
    image_code = FileAdapter(input_filename)
    encryptor = Encryptor(key)

    encrypted_data = encryptor.encrypt(image_code)

    with open(output_filename, "wb") as file:
        file.write(encrypted_data)

def decrypted_file(input_filename, output_filename, key):
    image_code = FileAdapter(input_filename)
    decrypt = Decryptor(key)

    decrypted_data = decrypt.decrypt(image_code)

    with open(output_filename, "wb") as file:
        file.write(decrypted_data)

encrypted_file("data/qr-code-jose.png", "data/qr-code-jose-encrypted.bin", key)
decrypted_file("data/qr-code-jose-encrypted.bin", "data/qr-code-jose-decrypted.png", key )
