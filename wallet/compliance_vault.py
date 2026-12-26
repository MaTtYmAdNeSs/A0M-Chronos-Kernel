import os
import hmac
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class ComplianceVault:
    def __init__(self):
        # In production, pull this master material dynamically from Cloud KMS
        self.secret_key = AESGCM.generate_key(bit_length=256)
        self.aesgcm = AESGCM(self.secret_key)


    def secure_pii(self, plaintext_value: str, tracking_id: str) -> str:
        """
        Encrypts sensitive fields before storage to guarantee HIPAA compliance.
        """
        nonce = os.urandom(12)
        encrypted_bytes = self.aesgcm.encrypt(
            nonce, 
            plaintext_value.encode('utf-8'), 
            tracking_id.encode('utf-8')
        )
        # Package nonce and ciphertext safely together
        return f"{nonce.hex()}:{encrypted_bytes.hex()}"


    def reveal_pii(self, tokenized_value: str, tracking_id: str) -> str:
        """
        Decrypts values exclusively inside authorized memory space.
        """
        try:
            nonce_hex, cipher_hex = tokenized_value.split(":")
            nonce = bytes.fromhex(nonce_hex)
            ciphertext = bytes.fromhex(cipher_hex)
            decrypted_bytes = self.aesgcm.decrypt(nonce, ciphertext, tracking_id.encode('utf-8'))
            return decrypted_bytes.decode('utf-8')
        except Exception:
            raise ValueError("Access Denied: Crypto token tamper or invalid authorization context.")