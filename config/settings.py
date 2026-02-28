import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(env_path)

class Config:
    """Base configuration"""
    BANKING_APP_URL = os.getenv('BANKING_APP_URL', 'http://localhost:8000')
    BANKING_APP_API_URL = os.getenv('BANKING_APP_API_URL', 'http://localhost:8000/api')
    API_TIMEOUT = int(os.getenv('API_TIMEOUT', 30))
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

class TestConfig(Config):
    """Testing configuration"""
    TEST_USER_EMAIL = os.getenv('TEST_USER_EMAIL', 'testuser@example.com')
    TEST_USER_PASSWORD = os.getenv('TEST_USER_PASSWORD', 'TestPassword123!')
    TEST_USER_2FA_SECRET = os.getenv('TEST_USER_2FA_SECRET', '')
    
class SecurityConfig:
    """Security configuration"""
    SSL_VERIFY = os.getenv('SSL_VERIFY', 'True') == 'True'
    ENCRYPTION_KEY = os.getenv('ENCRYPTION_KEY', '')
    MIN_PASSWORD_LENGTH = 12
    MAX_LOGIN_ATTEMPTS = 3
    SESSION_TIMEOUT_MINUTES = 15
    
class ComplianceConfig:
    """Compliance configuration"""
    PCI_DSS_ENABLED = os.getenv('PCI_DSS_ENABLED', 'True') == 'True'
    GDPR_ENABLED = os.getenv('GDPR_ENABLED', 'True') == 'True'
    DATA_RETENTION_DAYS = 2555  # 7 years for PCI DSS
    ENCRYPT_SENSITIVE_DATA = True
