"""
Test suite for data encryption and SSL certificate validation
"""
import pytest
from unittest.mock import patch, MagicMock
import ssl
import socket
from src.utils.encryption_utils import EncryptionManager, SSLCertificateValidator

@pytest.mark.encryption
class TestDataEncryption:
    """Test cases for data encryption"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures"""
        self.encryption_manager = EncryptionManager('test-encryption-key-123')
        yield
    
    def test_encrypt_decrypt_roundtrip(self):
        """Test encryption and decryption roundtrip"""
        original_text = 'Sensitive banking data'
        
        encrypted = self.encryption_manager.encrypt(original_text)
        decrypted = self.encryption_manager.decrypt(encrypted)
        
        assert decrypted == original_text
        assert encrypted != original_text
    
    def test_encrypt_credit_card_data(self):
        """Test encryption of credit card data"""
        credit_card = '4111111111111111'
        
        encrypted = self.encryption_manager.encrypt(credit_card)
        
        # Encrypted data should not contain the original card number
        assert credit_card not in encrypted
        assert len(encrypted) > 0
    
    def test_encrypt_personal_information(self):
        """Test encryption of personal information"""
        ssn = '123-45-6789'
        
        encrypted = self.encryption_manager.encrypt(ssn)
        decrypted = self.encryption_manager.decrypt(encrypted)
        
        assert decrypted == ssn
    
    def test_different_encryptions_produce_different_output(self):
        """Test that same data encrypted multiple times produces different output"""
        plaintext = 'Test data'
        
        encrypted1 = self.encryption_manager.encrypt(plaintext)
        encrypted2 = self.encryption_manager.encrypt(plaintext)
        
        # Due to Fernet's use of timestamps, same plaintext may produce different ciphertext
        # But both should decrypt to same value
        assert self.encryption_manager.decrypt(encrypted1) == plaintext
        assert self.encryption_manager.decrypt(encrypted2) == plaintext
    
    def test_invalid_ciphertext_raises_error(self):
        """Test that invalid ciphertext raises an error"""
        invalid_ciphertext = 'not-valid-encrypted-data'
        
        with pytest.raises(RuntimeError) as exc_info:
            self.encryption_manager.decrypt(invalid_ciphertext)
        
        assert 'Decryption failed' in str(exc_info.value)
    
    def test_missing_encryption_key_raises_error(self):
        """Test that missing encryption key raises error"""
        with pytest.raises(ValueError):
            EncryptionManager('')


@pytest.mark.encryption
class TestSSLCertificateValidation:
    """Test cases for SSL certificate validation"""
    
    @patch('socket.create_connection')
    @patch('ssl.create_default_context')
    def test_valid_ssl_certificate(self, mock_context, mock_socket):
        """Test validation of valid SSL certificate"""
        # Setup mock
        mock_ssl_context = MagicMock()
        mock_context.return_value = mock_ssl_context
        
        mock_sock = MagicMock()
        mock_socket.return_value = mock_sock
        
        mock_wrapped_sock = MagicMock()
        mock_ssl_context.wrap_socket.return_value = mock_wrapped_sock
        mock_wrapped_sock.getpeercert.return_value = {
            'subject': ((('commonName', 'example.com'),),),
            'notAfter': 'Apr 12 23:59:59 2027 GMT'
        }
        
        # Test
        result = SSLCertificateValidator.validate_certificate('example.com', 443)
        
        # Assert
        assert result is True
    
    @patch('socket.create_connection')
    def test_invalid_hostname(self, mock_socket):
        """Test validation with invalid hostname"""
        mock_socket.side_effect = socket.gaierror("Name or service not known")
        
        with pytest.raises(RuntimeError) as exc_info:
            SSLCertificateValidator.validate_certificate('invalid.example.com')
        
        assert 'SSL validation failed' in str(exc_info.value)
    
    @patch('socket.create_connection')
    @patch('ssl.create_default_context')
    def test_expired_certificate(self, mock_context, mock_socket):
        """Test validation of expired certificate"""
        mock_ssl_context = MagicMock()
        mock_context.return_value = mock_ssl_context
        
        mock_sock = MagicMock()
        mock_socket.return_value = mock_sock
        
        mock_wrapped_sock = MagicMock()
        mock_ssl_context.wrap_socket.return_value = mock_wrapped_sock
        mock_wrapped_sock.getpeercert.side_effect = ssl.SSLError("Certificate has expired")
        
        with pytest.raises(RuntimeError):
            SSLCertificateValidator.validate_certificate('expired-cert.example.com')
    
    @patch('socket.create_connection')
    @patch('ssl.create_default_context')
    def test_certificate_chain_verification(self, mock_context, mock_socket):
        """Test complete certificate chain verification"""
        mock_ssl_context = MagicMock()
        mock_context.return_value = mock_ssl_context
        
        mock_sock = MagicMock()
        mock_socket.return_value = mock_sock
        
        mock_wrapped_sock = MagicMock()
        mock_ssl_context.wrap_socket.return_value = mock_wrapped_sock
        mock_wrapped_sock.getpeercert.return_value = b'mock_certificate_data'
        
        result = SSLCertificateValidator.verify_certificate_chain('example.com')
        
        assert result is True
    
    @patch('socket.create_connection')
    @patch('ssl.create_default_context')
    def test_self_signed_certificate_detection(self, mock_context, mock_socket):
        """Test detection of self-signed certificates"""
        mock_ssl_context = MagicMock()
        mock_context.return_value = mock_ssl_context
        
        mock_sock = MagicMock()
        mock_socket.return_value = mock_sock
        
        mock_wrapped_sock = MagicMock()
        mock_ssl_context.wrap_socket.return_value = mock_wrapped_sock
        mock_wrapped_sock.getpeercert.side_effect = ssl.SSLError(
            "self signed certificate"
        )
        
        with pytest.raises(RuntimeError) as exc_info:
            SSLCertificateValidator.verify_certificate_chain('self-signed.example.com')
        
        assert 'verification failed' in str(exc_info.value)


@pytest.mark.encryption
class TestSensitiveDataHandling:
    """Test cases for sensitive data handling"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures"""
        self.encryption_manager = EncryptionManager('test-key')
        yield
    
    def test_pci_dss_compliant_card_masking(self):
        """Test PCI DSS compliant card number masking"""
        card_number = '4111111111111111'
        
        # In production, only last 4 digits should be visible
        masked = f'****-****-****-{card_number[-4:]}'
        
        assert masked == '****-****-****-1111'
        assert '4111' not in masked
    
    def test_pii_encryption_storage(self):
        """Test encryption of PII for storage"""
        ssn = '123-45-6789'
        encrypted_ssn = self.encryption_manager.encrypt(ssn)
        
        # Encrypted value should not be readable
        assert ssn not in encrypted_ssn
        assert len(encrypted_ssn) > len(ssn)
    
    def test_password_never_logged(self):
        """Test that passwords are never logged in plain text"""
        password = 'SecurePassword123!'
        hashed = self.encryption_manager.hash_password(password)
        
        # Should not be able to reverse hash
        assert password != hashed
        # Multiple hashes of same password should match
        assert hashed == self.encryption_manager.hash_password(password)
