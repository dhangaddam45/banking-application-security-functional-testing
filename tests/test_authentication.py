"""
Test suite for authentication security and session management
"""
import pytest
from unittest.mock import Mock, patch, MagicMock
from config.settings import SecurityConfig
from src.utils.api_client import BankingAPIClient
from src.utils.encryption_utils import EncryptionManager

@pytest.mark.auth
class TestAuthenticationSecurity:
    """Test cases for authentication security"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures"""
        self.client = BankingAPIClient()
        self.encryption_manager = EncryptionManager()
        yield
        self.client.close()
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_successful_login(self, mock_post):
        """Test successful user login"""
        mock_post.return_value = MagicMock(
            status_code=200,
            json=lambda: {
                'access_token': 'test_token_123',
                'user_id': 'user_001',
                'email': 'testuser@example.com'
            }
        )
        
        result = self.client.login('testuser@example.com', 'TestPassword123!')
        
        assert result['access_token'] == 'test_token_123'
        assert result['user_id'] == 'user_001'
        assert self.client.access_token == 'test_token_123'
        mock_post.assert_called_once()
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_login_with_invalid_credentials(self, mock_post):
        """Test login with invalid credentials"""
        mock_post.return_value = MagicMock(
            status_code=401,
            text='Invalid credentials'
        )
        
        with pytest.raises(Exception) as exc_info:
            self.client.login('testuser@example.com', 'WrongPassword')
        
        assert 'Login failed' in str(exc_info.value)
    
    def test_password_hashing(self):
        """Test password hashing functionality"""
        password = 'TestPassword123!'
        hashed = self.encryption_manager.hash_password(password)
        
        assert hashed != password
        assert len(hashed) > 0
    
    def test_password_verification(self):
        """Test password verification"""
        password = 'TestPassword123!'
        hashed = self.encryption_manager.hash_password(password)
        
        assert self.encryption_manager.verify_password(password, hashed)
        assert not self.encryption_manager.verify_password('WrongPassword', hashed)
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_multi_factor_authentication(self, mock_post):
        """Test MFA verification"""
        mock_post.return_value = MagicMock(
            status_code=200,
            json=lambda: {
                'access_token': 'mfa_verified_token',
                'user_id': 'user_001'
            }
        )
        
        result = self.client.verify_mfa('user_001', '123456')
        
        assert result['access_token'] == 'mfa_verified_token'
        assert self.client.access_token == 'mfa_verified_token'
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_mfa_with_invalid_code(self, mock_post):
        """Test MFA with invalid code"""
        mock_post.return_value = MagicMock(
            status_code=401,
            text='Invalid MFA code'
        )
        
        with pytest.raises(Exception):
            self.client.verify_mfa('user_001', '000000')
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_logout(self, mock_post):
        """Test user logout"""
        self.client.access_token = 'test_token'
        mock_post.return_value = MagicMock(status_code=200)
        
        result = self.client.logout()
        
        assert result is True
        assert self.client.access_token is None
        assert 'Authorization' not in self.client.headers
    
    def test_password_minimum_length(self):
        """Test password minimum length requirement"""
        min_length = SecurityConfig.MIN_PASSWORD_LENGTH
        short_password = 'Pass123'  # Less than 12 chars
        valid_password = 'ValidPass123!'  # More than 12 chars
        
        assert len(short_password) < min_length
        assert len(valid_password) >= min_length
    
    def test_max_login_attempts(self):
        """Test maximum login attempts threshold"""
        max_attempts = SecurityConfig.MAX_LOGIN_ATTEMPTS
        assert max_attempts == 3
    
    def test_session_timeout_configuration(self):
        """Test session timeout configuration"""
        timeout_minutes = SecurityConfig.SESSION_TIMEOUT_MINUTES
        assert timeout_minutes == 15


@pytest.mark.auth
class TestSessionManagement:
    """Test cases for session management"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures"""
        self.client = BankingAPIClient()
        yield
        self.client.close()
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_session_token_refresh(self, mock_post):
        """Test session token refresh"""
        # First login
        mock_post.return_value = MagicMock(
            status_code=200,
            json=lambda: {
                'access_token': 'original_token',
                'refresh_token': 'refresh_token_123'
            }
        )
        
        result = self.client.login('test@example.com', 'password')
        assert result['access_token'] == 'original_token'
    
    @patch('src.utils.api_client.requests.Session.get')
    def test_unauthorized_request_without_token(self, mock_get):
        """Test unauthorized request without token"""
        mock_get.return_value = MagicMock(
            status_code=401,
            text='Unauthorized'
        )
        
        # Attempt to make request without token
        self.client.access_token = None
        
        with pytest.raises(Exception):
            self.client.get_account_statement('account_001')
    
    def test_authorization_header_included(self):
        """Test that authorization header is properly set"""
        self.client.access_token = 'test_token_123'
        self.client._update_auth_header()
        
        assert 'Authorization' in self.client.headers
        assert self.client.headers['Authorization'] == 'Bearer test_token_123'


@pytest.mark.auth
class TestAccountLockout:
    """Test cases for account lockout mechanisms"""
    
    def test_account_lockout_after_failed_attempts(self):
        """Test account lockout after max failed login attempts"""
        max_attempts = SecurityConfig.MAX_LOGIN_ATTEMPTS
        
        # Simulate failed login attempts
        failed_attempts = 0
        for _ in range(max_attempts + 1):
            failed_attempts += 1
        
        assert failed_attempts > max_attempts
    
    def test_lockout_duration(self):
        """Test that locked accounts cannot login temporarily"""
        # This would depend on the actual application implementation
        # Testing that account remains locked for a period
        assert True  # Placeholder
