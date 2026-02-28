# Banking Application Security & Functional Testing

A comprehensive test automation suite for banking applications focusing on security, data integrity, and transaction accuracy.

## Project Overview

This project provides a robust automation framework for testing banking applications with emphasis on:
- **Authentication Security**: Multi-factor authentication, session management, account lockout
- **Transaction Processing**: Fund transfers, bill payments, account statements
- **Data Encryption**: Sensitive data handling, SSL certificate validation
- **Compliance Testing**: PCI DSS, GDPR compliance validation
- **Error Handling**: Invalid transaction scenarios, network failures

## Directory Structure

```
.
├── config/
│   └── settings.py                 # Configuration management
├── src/
│   └── utils/
│       ├── api_client.py          # Banking API client
│       └── encryption_utils.py    # Encryption utilities
├── tests/
│   ├── test_authentication.py      # Authentication & session tests
│   ├── test_transactions.py        # Transaction processing tests
│   ├── test_encryption.py          # Data encryption & SSL tests
│   ├── test_compliance.py          # Compliance testing (PCI DSS, GDPR)
│   └── test_error_handling.py      # Error handling & network failure tests
├── .env.example                    # Environment variables template
├── requirements.txt                # Python dependencies
├── pytest.ini                      # Pytest configuration
└── README.md                       # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. **Clone or download the project**
   ```bash
   cd "Breaking Application Security Functional Testing"
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   # Copy the example environment file
   copy .env.example .env
   
   # Edit .env with your specific configuration
   # Required configuration:
   # - BANKING_APP_URL: Your banking application URL
   # - TEST_USER_EMAIL: Test user email
   # - TEST_USER_PASSWORD: Test user password
   # - ENCRYPTION_KEY: Encryption key for sensitive data
   ```

## Running Tests

### Run All Tests
```bash
pytest
```

### Run Tests by Category

```bash
# Authentication & Session Management
pytest -m auth

# Transaction Processing
pytest -m transaction

# Data Encryption & SSL
pytest -m encryption

# Compliance Testing
pytest -m compliance

# Error Handling
pytest -m error_handling

# Security Tests
pytest -m security
```

### Run with Coverage Report
```bash
pytest --cov=src --cov=tests --cov-report=html
```

### Verbose Output
```bash
pytest -v
```

### Generate HTML Report
```bash
pytest --html=report.html --self-contained-html
```

## Test Categories

### 1. Authentication Security (`test_authentication.py`)
Tests for:
- Successful user login
- Invalid credentials handling
- Password hashing and verification
- Multi-factor authentication (MFA)
- Session management and token refresh
- Account lockout mechanisms
- Authorization header validation

### 2. Transaction Processing (`test_transactions.py`)
Tests for:
- Fund transfers between accounts
- Bill payments
- Account statement retrieval
- Date range filtering
- Transaction amount validation
- Insufficient funds handling
- Invalid account number handling

### 3. Data Encryption (`test_encryption.py`)
Tests for:
- Encryption/decryption roundtrips
- Credit card data encryption
- Personal information encryption
- SSL/TLS certificate validation
- Certificate chain verification
- Self-signed certificate detection
- PCI DSS compliant data masking

### 4. Compliance Testing (`test_compliance.py`)
Tests for:
- PCI DSS compliance verification
- GDPR compliance requirements
- Data encryption standards
- Data retention policies
- Access control implementation
- Regular security testing
- User rights (access, erasure, portability)

### 5. Error Handling (`test_error_handling.py`)
Tests for:
- HTTP error responses (400, 401, 403, 404, 500, etc.)
- Network failures (timeout, connection refused, DNS failures)
- Invalid transaction scenarios
- Service unavailability handling
- Duplicate transaction detection
- Graceful error recovery

## Key Components

### BankingAPIClient
Located in `src/utils/api_client.py`

```python
from src.utils.api_client import BankingAPIClient

client = BankingAPIClient()
client.login('user@example.com', 'password')
result = client.transfer_funds('1000001', '1000002', 500.00)
client.logout()
```

### EncryptionManager
Located in `src/utils/encryption_utils.py`

```python
from src.utils.encryption_utils import EncryptionManager

manager = EncryptionManager('encryption-key')
encrypted = manager.encrypt('sensitive data')
decrypted = manager.decrypt(encrypted)
hashed = manager.hash_password('password')
```

### SSLCertificateValidator
Located in `src/utils/encryption_utils.py`

```python
from src.utils.encryption_utils import SSLCertificateValidator

is_valid = SSLCertificateValidator.validate_certificate('example.com')
has_valid_chain = SSLCertificateValidator.verify_certificate_chain('example.com')
```

## Configuration

The project uses environment variables for configuration. See `.env.example` for all available options.

### Key Configuration Variables

- **BANKING_APP_URL**: The URL of the banking application
- **BANKING_APP_API_URL**: The API endpoint URL
- **TEST_USER_EMAIL**: Email for test user account
- **TEST_USER_PASSWORD**: Password for test user account
- **ENCRYPTION_KEY**: Master encryption key
- **SSL_VERIFY**: Whether to verify SSL certificates (True/False)
- **API_TIMEOUT**: API request timeout in seconds
- **PCI_DSS_ENABLED**: Enable PCI DSS compliance checks
- **GDPR_ENABLED**: Enable GDPR compliance checks

## Security Best Practices

1. **Never commit `.env` files** - Use `.env.example` as template
2. **Encrypt sensitive data** - Use EncryptionManager for PII and payment data
3. **Validate SSL certificates** - Verify HTTPS connections
4. **Use strong passwords** - Minimum 12 characters
5. **Implement access logging** - Track all sensitive data access
6. **Regular updates** - Keep dependencies up to date
7. **Secure credential storage** - Use environment variables or secure vaults

## Compliance Coverage

### PCI DSS
- ✓ Data encryption (Requirement 3.4)
- ✓ SSL/TLS for transmission (Requirement 4)
- ✓ Access control (Requirement 7)
- ✓ Regular security testing (Requirement 11)
- ✓ Audit trail maintenance (Requirement 10)

### GDPR
- ✓ Data protection by design
- ✓ Encryption at rest and in transit
- ✓ Right to access
- ✓ Right to erasure
- ✓ Data portability
- ✓ Breach notification procedures
- ✓ Privacy by design

## Troubleshooting

### Import Errors
If you encounter import errors, ensure:
1. You're in the correct virtual environment
2. All dependencies are installed: `pip install -r requirements.txt`
3. The project root is in your Python path

### API Connection Issues
1. Verify `BANKING_APP_URL` is correctly configured
2. Ensure the banking application is running
3. Check SSL certificates if using HTTPS
4. Verify network connectivity and firewall rules

### Test Failures
1. Check test user credentials in `.env`
2. Verify database is initialized with test data
3. Review test logs for specific error messages
4. Check SSL certificate validity for encryption tests

## Contributing

When adding new tests:
1. Follow the existing test structure and naming conventions
2. Use appropriate pytest markers (@pytest.mark.category)
3. Add docstrings to test functions
4. Mock external API calls in unit tests
5. Update this README with new test coverage

## License

This project is provided as-is for testing and development purposes.

## Support

For issues or questions:
1. Review the test documentation
2. Check the configuration in `.env`
3. Run tests with `-v` (verbose) flag for detailed output
4. Consult the pytest documentation: https://pytest.org/
