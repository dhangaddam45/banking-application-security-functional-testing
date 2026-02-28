"""
Test suite for transaction processing and fund transfers
"""
import pytest
from unittest.mock import Mock, patch, MagicMock
from decimal import Decimal
from src.utils.api_client import BankingAPIClient

@pytest.mark.transaction
class TestTransactionProcessing:
    """Test cases for transaction processing"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures"""
        self.client = BankingAPIClient()
        self.client.access_token = 'test_token'
        self.client._update_auth_header()
        yield
        self.client.close()
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_fund_transfer_success(self, mock_post):
        """Test successful fund transfer"""
        mock_post.return_value = MagicMock(
            status_code=200,
            json=lambda: {
                'transaction_id': 'txn_001',
                'status': 'completed',
                'from_account': '1000001',
                'to_account': '1000002',
                'amount': 500.00,
                'timestamp': '2026-02-28T10:30:00Z'
            }
        )
        
        result = self.client.transfer_funds('1000001', '1000002', 500.00)
        
        assert result['transaction_id'] == 'txn_001'
        assert result['status'] == 'completed'
        assert result['amount'] == 500.00
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_fund_transfer_insufficient_funds(self, mock_post):
        """Test fund transfer with insufficient funds"""
        mock_post.return_value = MagicMock(
            status_code=400,
            text='Insufficient funds'
        )
        
        with pytest.raises(Exception) as exc_info:
            self.client.transfer_funds('1000001', '1000002', 10000.00)
        
        assert 'Transfer failed' in str(exc_info.value)
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_fund_transfer_invalid_account(self, mock_post):
        """Test fund transfer to invalid account"""
        mock_post.return_value = MagicMock(
            status_code=400,
            text='Invalid account number'
        )
        
        with pytest.raises(Exception):
            self.client.transfer_funds('1000001', 'INVALID', 500.00)
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_fund_transfer_with_description(self, mock_post):
        """Test fund transfer with transaction description"""
        mock_post.return_value = MagicMock(
            status_code=200,
            json=lambda: {
                'transaction_id': 'txn_002',
                'status': 'completed',
                'description': 'Monthly rent payment'
            }
        )
        
        result = self.client.transfer_funds(
            '1000001', '1000002', 1500.00, 
            'Monthly rent payment'
        )
        
        assert result['description'] == 'Monthly rent payment'
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_bill_payment(self, mock_post):
        """Test bill payment functionality"""
        mock_post.return_value = MagicMock(
            status_code=200,
            json=lambda: {
                'payment_id': 'pay_001',
                'status': 'completed',
                'biller': 'Electric Company',
                'amount': 150.50
            }
        )
        
        result = self.client.pay_bill('1000001', 'biller_123', 150.50)
        
        assert result['payment_id'] == 'pay_001'
        assert result['status'] == 'completed'
        assert result['amount'] == 150.50
    
    @patch('src.utils.api_client.requests.Session.get')
    def test_account_statement_retrieval(self, mock_get):
        """Test account statement retrieval"""
        mock_get.return_value = MagicMock(
            status_code=200,
            json=lambda: {
                'account_id': '1000001',
                'balance': 50000.00,
                'transactions': [
                    {
                        'id': 'txn_001',
                        'date': '2026-02-28',
                        'description': 'Transfer Out',
                        'amount': -500.00
                    },
                    {
                        'id': 'txn_002',
                        'date': '2026-02-27',
                        'description': 'Salary Deposit',
                        'amount': 5000.00
                    }
                ]
            }
        )
        
        result = self.client.get_account_statement('1000001')
        
        assert result['account_id'] == '1000001'
        assert result['balance'] == 50000.00
        assert len(result['transactions']) == 2
    
    @patch('src.utils.api_client.requests.Session.get')
    def test_account_statement_with_date_range(self, mock_get):
        """Test account statement with date range filter"""
        mock_get.return_value = MagicMock(
            status_code=200,
            json=lambda: {
                'account_id': '1000001',
                'transactions': []
            }
        )
        
        result = self.client.get_account_statement(
            '1000001',
            start_date='2026-01-01',
            end_date='2026-02-28'
        )
        
        assert result['account_id'] == '1000001'
        mock_get.assert_called_once()


@pytest.mark.transaction
class TestTransactionAmounts:
    """Test cases for transaction amount validation"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test fixtures"""
        self.client = BankingAPIClient()
        self.client.access_token = 'test_token'
        self.client._update_auth_header()
        yield
        self.client.close()
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_zero_amount_transfer(self, mock_post):
        """Test transfer with zero amount"""
        mock_post.return_value = MagicMock(
            status_code=400,
            text='Amount must be greater than zero'
        )
        
        with pytest.raises(Exception):
            self.client.transfer_funds('1000001', '1000002', 0)
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_negative_amount_transfer(self, mock_post):
        """Test transfer with negative amount"""
        mock_post.return_value = MagicMock(
            status_code=400,
            text='Amount cannot be negative'
        )
        
        with pytest.raises(Exception):
            self.client.transfer_funds('1000001', '1000002', -100.00)
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_large_amount_transfer(self, mock_post):
        """Test transfer with large amount"""
        mock_post.return_value = MagicMock(
            status_code=200,
            json=lambda: {
                'transaction_id': 'txn_large',
                'status': 'completed',
                'amount': 999999.99
            }
        )
        
        result = self.client.transfer_funds('1000001', '1000002', 999999.99)
        assert result['amount'] == 999999.99
    
    @patch('src.utils.api_client.requests.Session.post')
    def test_decimal_amount_transfer(self, mock_post):
        """Test transfer with decimal amounts"""
        mock_post.return_value = MagicMock(
            status_code=200,
            json=lambda: {
                'transaction_id': 'txn_decimal',
                'status': 'completed',
                'amount': 123.45
            }
        )
        
        result = self.client.transfer_funds('1000001', '1000002', 123.45)
        assert result['amount'] == 123.45
