"""
Tests para los servicios de PanaPay
"""

import pytest
from panapay.services import PaymentService
from panapay.models import TransactionType, TransactionStatus


class TestPaymentService:
    """Tests para el servicio de pagos"""
    
    def setup_method(self):
        """Configurar antes de cada test"""
        self.service = PaymentService()
    
    def test_create_user(self):
        """Test crear usuario"""
        user = self.service.create_user("Juan Pérez", "juan@example.com", "555-1234")
        assert user.name == "Juan Pérez"
        assert user.id in self.service.users
    
    def test_create_account(self):
        """Test crear cuenta"""
        user = self.service.create_user("María López", "maria@example.com", "555-5678")
        account = self.service.create_account(user.id, initial_balance=1000.0)
        assert account.user_id == user.id
        assert account.balance == 1000.0
        assert account.id in self.service.accounts
    
    def test_create_account_invalid_user(self):
        """Test crear cuenta con usuario inválido"""
        with pytest.raises(ValueError, match="Usuario no encontrado"):
            self.service.create_account("invalid_user_id")
    
    def test_deposit(self):
        """Test depósito en cuenta"""
        user = self.service.create_user("Pedro García", "pedro@example.com", "555-9012")
        account = self.service.create_account(user.id, initial_balance=500.0)
        
        transaction = self.service.deposit(account.id, 200.0, "Depósito de prueba")
        
        assert transaction.amount == 200.0
        assert transaction.status == TransactionStatus.COMPLETED
        assert transaction.transaction_type == TransactionType.DEPOSIT
        assert self.service.get_account_balance(account.id) == 700.0
    
    def test_deposit_invalid_account(self):
        """Test depósito en cuenta inválida"""
        with pytest.raises(ValueError, match="Cuenta no encontrada"):
            self.service.deposit("invalid_account_id", 100.0)
    
    def test_withdraw(self):
        """Test retiro de cuenta"""
        user = self.service.create_user("Ana Martínez", "ana@example.com", "555-3456")
        account = self.service.create_account(user.id, initial_balance=1000.0)
        
        transaction = self.service.withdraw(account.id, 300.0, "Retiro de prueba")
        
        assert transaction.amount == 300.0
        assert transaction.status == TransactionStatus.COMPLETED
        assert transaction.transaction_type == TransactionType.WITHDRAWAL
        assert self.service.get_account_balance(account.id) == 700.0
    
    def test_withdraw_insufficient_funds(self):
        """Test retiro con fondos insuficientes"""
        user = self.service.create_user("Carlos Sánchez", "carlos@example.com", "555-7890")
        account = self.service.create_account(user.id, initial_balance=100.0)
        
        with pytest.raises(ValueError, match="Saldo insuficiente"):
            self.service.withdraw(account.id, 200.0)
    
    def test_transfer(self):
        """Test transferencia entre cuentas"""
        user1 = self.service.create_user("Luis Rodríguez", "luis@example.com", "555-1111")
        user2 = self.service.create_user("Elena Torres", "elena@example.com", "555-2222")
        
        account1 = self.service.create_account(user1.id, initial_balance=1000.0)
        account2 = self.service.create_account(user2.id, initial_balance=500.0)
        
        transaction = self.service.transfer(account1.id, account2.id, 250.0, "Transferencia de prueba")
        
        assert transaction.amount == 250.0
        assert transaction.status == TransactionStatus.COMPLETED
        assert transaction.transaction_type == TransactionType.TRANSFER
        assert self.service.get_account_balance(account1.id) == 750.0
        assert self.service.get_account_balance(account2.id) == 750.0
    
    def test_transfer_insufficient_funds(self):
        """Test transferencia con fondos insuficientes"""
        user1 = self.service.create_user("Miguel Flores", "miguel@example.com", "555-3333")
        user2 = self.service.create_user("Sofia Ramírez", "sofia@example.com", "555-4444")
        
        account1 = self.service.create_account(user1.id, initial_balance=100.0)
        account2 = self.service.create_account(user2.id, initial_balance=0.0)
        
        with pytest.raises(ValueError, match="Saldo insuficiente"):
            self.service.transfer(account1.id, account2.id, 200.0)
    
    def test_transfer_different_currencies(self):
        """Test transferencia entre cuentas con diferente moneda"""
        user1 = self.service.create_user("Ricardo Castro", "ricardo@example.com", "555-5555")
        user2 = self.service.create_user("Laura Vargas", "laura@example.com", "555-6666")
        
        account1 = self.service.create_account(user1.id, initial_balance=1000.0, currency="USD")
        account2 = self.service.create_account(user2.id, initial_balance=500.0, currency="EUR")
        
        with pytest.raises(ValueError, match="Las cuentas deben tener la misma moneda"):
            self.service.transfer(account1.id, account2.id, 100.0)
    
    def test_get_account_transactions(self):
        """Test obtener transacciones de una cuenta"""
        user = self.service.create_user("Jorge Mendoza", "jorge@example.com", "555-7777")
        account = self.service.create_account(user.id, initial_balance=500.0)
        
        self.service.deposit(account.id, 200.0)
        self.service.withdraw(account.id, 100.0)
        
        transactions = self.service.get_account_transactions(account.id)
        assert len(transactions) == 2
    
    def test_get_user_accounts(self):
        """Test obtener cuentas de un usuario"""
        user = self.service.create_user("Patricia Ruiz", "patricia@example.com", "555-8888")
        
        account1 = self.service.create_account(user.id, initial_balance=1000.0, currency="USD")
        account2 = self.service.create_account(user.id, initial_balance=500.0, currency="EUR")
        
        accounts = self.service.get_user_accounts(user.id)
        assert len(accounts) == 2
        assert account1 in accounts
        assert account2 in accounts
