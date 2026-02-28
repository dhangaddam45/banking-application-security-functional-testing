"""
API client for banking application testing
"""
import requests
import json
from typing import Dict, Any, Optional
from config.settings import TestConfig, SecurityConfig

class BankingAPIClient:
    """Client for interacting with banking application API"""
    
    def __init__(self, base_url: Optional[str] = None):
        self.base_url = base_url or TestConfig.BANKING_APP_API_URL
        self.session = requests.Session()
        self.session.verify = SecurityConfig.SSL_VERIFY
        self.timeout = TestConfig.API_TIMEOUT
        self.headers = self._get_default_headers()
        self.access_token = None
    
    def _get_default_headers(self) -> Dict[str, str]:
        """Get default headers for API requests"""
        return {
            'Content-Type': 'application/json',
            'User-Agent': 'BankingAppTestSuite/1.0'
        }
    
    def _update_auth_header(self):
        """Update authorization header with current token"""
        if self.access_token:
            self.headers['Authorization'] = f'Bearer {self.access_token}'
    
    def login(self, email: str, password: str) -> Dict[str, Any]:
        """
        Authenticate user and obtain access token
        
        Args:
            email: User email
            password: User password
            
        Returns:
            Response containing access token and user info
        """
        endpoint = f'{self.base_url}/auth/login'
        payload = {
            'email': email,
            'password': password
        }
        
        response = self.session.post(
            endpoint,
            json=payload,
            headers=self.headers,
            timeout=self.timeout
        )
        
        if response.status_code == 200:
            data = response.json()
            self.access_token = data.get('access_token')
            self._update_auth_header()
            return data
        else:
            raise Exception(f"Login failed: {response.text}")
    
    def logout(self) -> bool:
        """Logout and clear session"""
        endpoint = f'{self.base_url}/auth/logout'
        self._update_auth_header()
        
        response = self.session.post(
            endpoint,
            headers=self.headers,
            timeout=self.timeout
        )
        
        if response.status_code == 200:
            self.access_token = None
            self.headers.pop('Authorization', None)
            return True
        return False
    
    def verify_mfa(self, user_id: str, mfa_code: str) -> Dict[str, Any]:
        """Verify multi-factor authentication code"""
        endpoint = f'{self.base_url}/auth/verify-mfa'
        payload = {
            'user_id': user_id,
            'mfa_code': mfa_code
        }
        
        response = self.session.post(
            endpoint,
            json=payload,
            headers=self.headers,
            timeout=self.timeout
        )
        
        if response.status_code == 200:
            data = response.json()
            self.access_token = data.get('access_token')
            self._update_auth_header()
            return data
        else:
            raise Exception(f"MFA verification failed: {response.text}")
    
    def transfer_funds(self, from_account: str, to_account: str, 
                      amount: float, description: str = '') -> Dict[str, Any]:
        """
        Transfer funds between accounts
        
        Args:
            from_account: Source account number
            to_account: Destination account number
            amount: Transfer amount
            description: Transaction description
            
        Returns:
            Transaction response
        """
        endpoint = f'{self.base_url}/transactions/transfer'
        payload = {
            'from_account': from_account,
            'to_account': to_account,
            'amount': amount,
            'description': description
        }
        
        self._update_auth_header()
        response = self.session.post(
            endpoint,
            json=payload,
            headers=self.headers,
            timeout=self.timeout
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Transfer failed: {response.text}")
    
    def get_account_statement(self, account_id: str, 
                             start_date: str = None, 
                             end_date: str = None) -> Dict[str, Any]:
        """Get account statement"""
        endpoint = f'{self.base_url}/accounts/{account_id}/statement'
        params = {}
        
        if start_date:
            params['start_date'] = start_date
        if end_date:
            params['end_date'] = end_date
        
        self._update_auth_header()
        response = self.session.get(
            endpoint,
            params=params,
            headers=self.headers,
            timeout=self.timeout
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Failed to get statement: {response.text}")
    
    def pay_bill(self, account_id: str, biller_id: str, 
                 amount: float) -> Dict[str, Any]:
        """Pay a bill"""
        endpoint = f'{self.base_url}/transactions/pay-bill'
        payload = {
            'account_id': account_id,
            'biller_id': biller_id,
            'amount': amount
        }
        
        self._update_auth_header()
        response = self.session.post(
            endpoint,
            json=payload,
            headers=self.headers,
            timeout=self.timeout
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Bill payment failed: {response.text}")
    
    def close(self):
        """Close the session"""
        self.session.close()
