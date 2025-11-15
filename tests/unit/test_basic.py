"""Basic unit tests."""

import pytest
from src.main.app import FinCrimeApp

class TestFinCrimeApp:
    """Test main application functionality."""
    
    def test_app_initialization(self):
        """Test app can be initialized."""
        app = FinCrimeApp()
        assert app.config is not None
        assert app.config['app_name'] == 'Financial Crime Analysis Demo'
    
    def test_suspicious_transaction_analysis(self):
        """Test suspicious transaction analysis scenario."""
        app = FinCrimeApp()
        result = app.run_suspicious_transaction_analysis()
        
        assert result['status'] == 'completed'
        assert result['total_transactions'] > 0
        assert result['suspicious_count'] >= 0
        assert result['alerts_generated'] >= 0
    
    def test_customer_risk_assessment(self):
        """Test customer risk assessment scenario."""
        app = FinCrimeApp()
        result = app.run_customer_risk_assessment()
        
        assert result['status'] == 'completed'
        assert result['customers_assessed'] > 0
        assert result['high_risk_count'] >= 0
    
    def test_regulatory_reporting(self):
        """Test regulatory reporting scenario."""
        app = FinCrimeApp()
        result = app.run_regulatory_reporting()
        
        assert result['status'] == 'completed'
        assert result['sars_generated'] >= 0
        assert result['reports_created'] >= 0
