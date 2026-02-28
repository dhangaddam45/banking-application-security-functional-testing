"""
Encryption utilities for secure data handling
"""
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2
from cryptography.hazmat.backends import default_backend
import base64
from config.settings import SecurityConfig

class EncryptionManager:
    """Manages data encryption and decryption"""
    
    def __init__(self, master_key: str = None):
        self.master_key = master_key or SecurityConfig.ENCRYPTION_KEY
        self.cipher = self._initialize_cipher()
    
    def _initialize_cipher(self) -> Fernet:
        """Initialize Fernet cipher with the master key"""
        if not self.master_key:
            raise ValueError("Encryption key not configured")
        
        # Derive key using PBKDF2
        kdf = PBKDF2(
            algorithm=hashes.SHA256(),
            length=32,
            salt=b'banking_app_salt',  # In production, use random salt
            iterations=100000,
            backend=default_backend()
        )
        key = base64.urlsafe_b64encode(
            kdf.derive(self.master_key.encode())
        )
        return Fernet(key)
    
    def encrypt(self, plaintext: str) -> str:
        """Encrypt plaintext data"""
        try:
            encrypted = self.cipher.encrypt(plaintext.encode())
            return encrypted.decode()
        except Exception as e:
            raise RuntimeError(f"Encryption failed: {str(e)}")
    
    def decrypt(self, ciphertext: str) -> str:
        """Decrypt ciphertext data"""
        try:
            decrypted = self.cipher.decrypt(ciphertext.encode())
            return decrypted.decode()
        except Exception as e:
            raise RuntimeError(f"Decryption failed: {str(e)}")
    
    def hash_password(self, password: str) -> str:
        """Hash a password using PBKDF2"""
        kdf = PBKDF2(
            algorithm=hashes.SHA256(),
            length=32,
            salt=b'password_salt',  # In production, use random salt per user
            iterations=100000,
            backend=default_backend()
        )
        hashed = base64.b64encode(kdf.derive(password.encode())).decode()
        return hashed
    
    def verify_password(self, password: str, hash_value: str) -> bool:
        """Verify a password against its hash"""
        return self.hash_password(password) == hash_value


class SSLCertificateValidator:
    """Validates SSL certificates and HTTPS connections"""
    
    @staticmethod
    def validate_certificate(hostname: str, port: int = 443) -> bool:
        """
        Validate SSL certificate for a hostname
        
        Args:
            hostname: The hostname to validate
            port: The port (default 443)
            
        Returns:
            True if certificate is valid, False otherwise
        """
        import ssl
        import socket
        
        try:
            context = ssl.create_default_context()
            with socket.create_connection((hostname, port), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    cert = ssock.getpeercert()
                    return cert is not None
        except Exception as e:
            raise RuntimeError(f"SSL validation failed for {hostname}: {str(e)}")
    
    @staticmethod
    def verify_certificate_chain(hostname: str, port: int = 443) -> bool:
        """Verify the complete certificate chain"""
        import ssl
        import socket
        
        try:
            context = ssl.create_default_context()
            with socket.create_connection((hostname, port), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    der_cert = ssock.getpeercert(binary_form=True)
                    return der_cert is not None
        except ssl.SSLError as e:
            raise RuntimeError(f"Certificate chain verification failed: {str(e)}")
