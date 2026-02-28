# QUICK START GUIDE

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies (1 minute)
```powershell
# Windows PowerShell
pip install -r requirements.txt
```

### Step 2: Configure Environment (1 minute)
```powershell
# Copy example configuration
copy .env.example .env

# Edit .env with your banking app details:
# - BANKING_APP_URL=http://localhost:8000
# - TEST_USER_EMAIL=testuser@example.com
# - TEST_USER_PASSWORD=YourPassword123!
# - ENCRYPTION_KEY=your-secret-key
```

### Step 3: Run Tests (2 minutes)
```powershell
# Run all tests
pytest -v

# Run by category
pytest -m auth          # Authentication tests (14 test cases)
pytest -m transaction   # Transaction tests (15 test cases)
pytest -m encryption    # Encryption tests (15 test cases)
pytest -m compliance    # Compliance tests (20+ test cases)
pytest -m error_handling # Error tests (25+ test cases)
```

### Step 4: View Results (1 minute)
```powershell
# Generate HTML report
pytest --html=report.html --self-contained-html

# View coverage
pytest --cov=src --cov=tests
```

---

## 📋 Key Test Categories

| Category | Tests | Coverage |
|----------|-------|----------|
| Authentication | 14 | Login, MFA, sessions, lockout |
| Transactions | 15 | Transfers, payments, statements |
| Encryption | 15 | Data encryption, SSL validation |
| Compliance | 20+ | PCI DSS, GDPR requirements |
| Error Handling | 25+ | HTTP errors, network failures |

---

## 🔧 Common Commands

```powershell
# Run everything (all 89+ tests)
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_authentication.py

# Run specific test
pytest tests/test_authentication.py::TestAuthenticationSecurity::test_successful_login

# Run with coverage report
pytest --cov=src --cov=tests --cov-report=html

# Run and stop at first failure
pytest -x

# Run last failed tests
pytest --lf

# Show print statements
pytest -s
```

---

## 📁 Project Structure

```
Breaking Application Security Functional Testing/
├── config/settings.py           - Configuration management
├── src/utils/
│   ├── api_client.py           - Banking API client
│   └── encryption_utils.py     - Encryption & SSL utilities
├── tests/
│   ├── test_authentication.py  - Auth tests
│   ├── test_transactions.py    - Transaction tests
│   ├── test_encryption.py      - Encryption tests
│   ├── test_compliance.py      - Compliance tests
│   └── test_error_handling.py  - Error handling tests
├── README.md                    - Full documentation
├── TESTING_GUIDE.md            - Detailed testing guide
├── PROJECT_SUMMARY.md          - Project overview
└── requirements.txt            - Dependencies
```

---

## 🔐 Key Features

✓ **Authentication Testing**
  - Login/logout
  - Multi-factor authentication (MFA)
  - Session management
  - Account lockout

✓ **Transaction Testing**
  - Fund transfers
  - Bill payments
  - Account statements
  - Amount validation

✓ **Security Testing**
  - Data encryption (Fernet)
  - SSL/TLS validation
  - Certificate verification
  - PCI DSS compliance

✓ **Compliance Testing**
  - PCI DSS requirements
  - GDPR requirements
  - Data retention policies
  - Access control

✓ **Error Handling**
  - HTTP error codes (400, 401, 403, 404, 500, etc.)
  - Network timeouts
  - Connection failures
  - Service unavailability

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError"
**Solution**: Reinstall dependencies
```powershell
pip install -r requirements.txt --force-reinstall
```

### Issue: "Connection refused"
**Solution**: Verify banking app is running
```powershell
# Check if service is running on configured URL
# Update BANKING_APP_URL in .env if needed
```

### Issue: "SSL certificate verification failed"
**Solution**: Check SSL or disable verification for testing
```powershell
# In .env: SSL_VERIFY=False  (development only!)
# Or fix SSL certificate issues
```

### Issue: "No tests found"
**Solution**: Ensure pytest can find tests
```powershell
# Run from project root directory
cd "Breaking Application Security Functional Testing"
pytest tests/
```

---

## 📊 Test Examples

### Authentication Test
```python
def test_successful_login():
    client = BankingAPIClient()
    result = client.login('test@example.com', 'password')
    assert result['access_token'] is not None
```

### Transaction Test
```python
def test_fund_transfer():
    client = BankingAPIClient()
    result = client.transfer_funds('1000001', '1000002', 500.00)
    assert result['status'] == 'completed'
```

### Encryption Test
```python
def test_encrypt_decrypt():
    manager = EncryptionManager('key')
    encrypted = manager.encrypt('sensitive data')
    decrypted = manager.decrypt(encrypted)
    assert decrypted == 'sensitive data'
```

### Compliance Test
```python
def test_pci_dss_compliance():
    assert ComplianceConfig.PCI_DSS_ENABLED is True
    assert ComplianceConfig.ENCRYPT_SENSITIVE_DATA is True
```

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| README.md | Complete project documentation |
| TESTING_GUIDE.md | Detailed testing instructions |
| PROJECT_SUMMARY.md | Implementation summary |
| .env.example | Configuration template |
| pytest.ini | Pytest settings |

---

## 🎯 What's Tested

### Authentication Security ✓
- [x] User login/logout
- [x] Password hashing
- [x] MFA verification
- [x] Session tokens
- [x] Authorization headers
- [x] Account lockout

### Transaction Processing ✓
- [x] Fund transfers
- [x] Bill payments
- [x] Account statements
- [x] Transaction validation
- [x] Amount limits
- [x] Insufficient funds

### Data Encryption ✓
- [x] Data encryption/decryption
- [x] SSL/TLS validation
- [x] Certificate chains
- [x] Credit card masking
- [x] PII protection
- [x] Self-signed cert detection

### Compliance ✓
- [x] PCI DSS Level 1
- [x] GDPR compliance
- [x] Data retention
- [x] Audit trails
- [x] Access control
- [x] Encryption

### Error Handling ✓
- [x] HTTP errors
- [x] Network timeouts
- [x] Connection failures
- [x] Invalid inputs
- [x] Duplicate transactions
- [x] Service unavailability

---

## 🚀 Next Steps

1. Configure `.env` with your banking app details
2. Run `pytest -v` to verify setup
3. Review the [README.md](README.md) for detailed documentation
4. Check [TESTING_GUIDE.md](TESTING_GUIDE.md) for advanced usage
5. Customize tests for your specific requirements

---

## 💡 Tips

- Use `-v` flag for verbose output
- Use `-m auth` to run specific category
- Use `--html` to generate reports
- Use `--cov` to check coverage
- Use `-x` to stop on first failure
- Use `-s` to see print statements

---

**Questions?** Check README.md or TESTING_GUIDE.md for detailed information.
