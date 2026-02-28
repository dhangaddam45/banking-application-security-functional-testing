# Banking Application Security & Functional Testing - Implementation Guide

## Quick Start

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment**
   ```bash
   copy .env.example .env
   # Edit .env with your configuration
   ```

3. **Run tests**
   ```bash
   pytest -v
   ```

## Project Structure Overview

### Configuration (`config/`)
- `settings.py`: Central configuration management
  - Handles all environment variables
  - Provides security and compliance settings
  - Manages database and API configurations

### Source Code (`src/`)
- `utils/api_client.py`: Banking API client for test interactions
  - Login/logout functionality
  - Fund transfers
  - Bill payments
  - Account statement retrieval
  - MFA verification

- `utils/encryption_utils.py`: Encryption and security utilities
  - Data encryption/decryption
  - Password hashing
  - SSL certificate validation
  - Certificate chain verification

### Tests (`tests/`)
- `test_authentication.py`: Authentication and session management
  - 14 test cases
  - Coverage: Login, MFA, session management, account lockout

- `test_transactions.py`: Transaction processing
  - 15 test cases
  - Coverage: Transfers, bill payments, statements, amount validation

- `test_encryption.py`: Data encryption and SSL validation
  - 15 test cases
  - Coverage: Encryption, SSL certificates, sensitive data handling

- `test_compliance.py`: Compliance testing
  - 20+ test cases
  - Coverage: PCI DSS and GDPR requirements

- `test_error_handling.py`: Error scenarios and network failures
  - 25+ test cases
  - Coverage: HTTP errors, network failures, invalid transactions

## Test Execution Examples

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov=tests

# Run specific category
pytest -m auth              # Authentication tests
pytest -m transaction       # Transaction tests
pytest -m encryption        # Encryption tests
pytest -m compliance        # Compliance tests
pytest -m error_handling    # Error handling tests

# Run with detailed output
pytest -v

# Generate HTML report
pytest --html=report.html --self-contained-html
```

## Key Testing Areas

### 1. Authentication Security
- ✓ Multi-factor authentication (MFA)
- ✓ Password hashing and verification
- ✓ Session management
- ✓ Token refresh
- ✓ Account lockout after failed attempts
- ✓ Authorization headers

### 2. Transaction Processing
- ✓ Fund transfers
- ✓ Bill payments
- ✓ Account statements
- ✓ Transaction amounts validation
- ✓ Insufficient funds error handling

### 3. Data Encryption
- ✓ Encryption/decryption
- ✓ SSL/TLS validation
- ✓ Certificate chain verification
- ✓ Credit card data masking
- ✓ Personal information protection

### 4. Compliance
- ✓ PCI DSS requirements
- ✓ GDPR requirements
- ✓ Data retention policies
- ✓ Access control
- ✓ Audit trails

### 5. Error Handling
- ✓ HTTP error responses (400, 401, 403, etc.)
- ✓ Network timeouts
- ✓ Connection failures
- ✓ Invalid transactions
- ✓ Service unavailability

## Environment Variables

```
# Application URLs
BANKING_APP_URL=http://localhost:8000
BANKING_APP_API_URL=http://localhost:8000/api

# Test Credentials
TEST_USER_EMAIL=testuser@example.com
TEST_USER_PASSWORD=TestPassword123!
TEST_USER_2FA_SECRET=JBSWY3DPEBLW64TMMQ======

# Security
SSL_VERIFY=True
ENCRYPTION_KEY=your-encryption-key-here
API_TIMEOUT=30

# Compliance
PCI_DSS_ENABLED=True
GDPR_ENABLED=True
LOG_LEVEL=INFO
```

## Integration with CI/CD

### GitHub Actions Example
```yaml
name: Security Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - run: pip install -r requirements.txt
      - run: pytest --cov=src --cov=tests
```

## Test Report Generation

Generate an HTML test report:
```bash
pytest --html=report.html --self-contained-html
```

The report will be saved as `report.html` and can be opened in any web browser.

## Extending the Test Suite

To add new tests:

1. Create a new test function in the appropriate test file
2. Use the `@pytest.mark.category` decorator
3. Add descriptive docstrings
4. Mock external dependencies
5. Follow existing naming conventions

Example:
```python
@pytest.mark.transaction
def test_new_feature():
    """Test description"""
    # Arrange
    # Act
    # Assert
```

## Security Considerations

- Never commit `.env` files with real credentials
- Use environment variables for sensitive configuration
- Always verify SSL certificates in production
- Encrypt sensitive data at rest and in transit
- Maintain audit logs for compliance
- Regularly update dependencies
- Conduct penetration testing

## Troubleshooting

### Tests won't run
1. Check Python version: `python --version` (3.8+)
2. Verify dependencies: `pip list`
3. Check PYTHONPATH includes project root

### API connection errors
1. Verify service is running
2. Check URL configuration in `.env`
3. Verify network connectivity
4. Check firewall rules

### Import errors
1. Ensure virtual environment is activated
2. Reinstall packages: `pip install -r requirements.txt --force-reinstall`
3. Check relative imports are correct

## Contact & Support

For questions or issues:
- Review test documentation in comments
- Check README.md for detailed information
- Review pytest documentation: https://pytest.org/
