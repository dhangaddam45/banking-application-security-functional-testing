"""
Pytest configuration and fixtures
"""
import pytest
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

@pytest.fixture(scope="session")
def test_config():
    """Load test configuration"""
    from config.settings import TestConfig
    return TestConfig

@pytest.fixture(scope="session")
def security_config():
    """Load security configuration"""
    from config.settings import SecurityConfig
    return SecurityConfig

@pytest.fixture(scope="session")
def compliance_config():
    """Load compliance configuration"""
    from config.settings import ComplianceConfig
    return ComplianceConfig

@pytest.fixture
def encryption_manager():
    """Create encryption manager instance"""
    from src.utils.encryption_utils import EncryptionManager
    return EncryptionManager()

@pytest.fixture
def api_client():
    """Create banking API client instance"""
    from src.utils.api_client import BankingAPIClient
    client = BankingAPIClient()
    yield client
    client.close()

@pytest.fixture
def sample_account_numbers():
    """Provide sample account numbers for testing"""
    return {
        'source': '1000001',
        'destination': '1000002',
        'invalid': 'INVALID123'
    }

@pytest.fixture
def sample_transaction_data():
    """Provide sample transaction data"""
    return {
        'from_account': '1000001',
        'to_account': '1000002',
        'amount': 500.00,
        'description': 'Test transfer'
    }

@pytest.fixture(autouse=True)
def reset_test_state():
    """Reset test state between test runs"""
    yield
    # Cleanup after each test if needed

def pytest_configure(config):
    """Configure pytest with custom markers"""
    config.addinivalue_line(
        "markers", "auth: Authentication and session management tests"
    )
    config.addinivalue_line(
        "markers", "transaction: Transaction processing tests"
    )
    config.addinivalue_line(
        "markers", "encryption: Data encryption and SSL tests"
    )
    config.addinivalue_line(
        "markers", "compliance: Compliance testing (PCI DSS, GDPR)"
    )
    config.addinivalue_line(
        "markers", "error_handling: Error handling and network failure tests"
    )
    config.addinivalue_line(
        "markers", "security: Security vulnerability tests"
    )

def pytest_collection_modifyitems(config, items):
    """Modify test collection"""
    for item in items:
        # Add markers based on test file names
        if "test_authentication" in item.nodeid:
            item.add_marker(pytest.mark.auth)
        elif "test_transactions" in item.nodeid:
            item.add_marker(pytest.mark.transaction)
        elif "test_encryption" in item.nodeid:
            item.add_marker(pytest.mark.encryption)
        elif "test_compliance" in item.nodeid:
            item.add_marker(pytest.mark.compliance)
        elif "test_error_handling" in item.nodeid:
            item.add_marker(pytest.mark.error_handling)
