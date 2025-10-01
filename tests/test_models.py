"""
Tests para los modelos de PanaPay
"""

import pytest
from datetime import datetime
from panapay.models import User, Account, Transaction, TransactionType, TransactionStatus


class TestUser:
    """Tests para el modelo User"""
    
    def test_create_user(self):
        """Test crear usuario"""
        user = User(id="", name="Juan Pérez", email="juan@example.com", phone="555-1234")
        assert user.name == "Juan Pérez"
        assert user.email == "juan@example.com"
        assert user.phone == "555-1234"
        assert user.id != ""
        assert isinstance(user.created_at, datetime)
    
    def test_user_with_id(self):
        """Test crear usuario con ID específico"""
        user = User(id="user123", name="María López", email="maria@example.com", phone="555-5678")
        assert user.id == "user123"


class TestAccount:
    """Tests para el modelo Account"""
    
    def test_create_account(self):
        """Test crear cuenta"""
        account = Account(id="", user_id="user123", balance=100.0)
        assert account.user_id == "user123"
        assert account.balance == 100.0
        assert account.currency == "USD"
        assert account.is_active is True
        assert account.id != ""
    
    def test_account_negative_balance(self):
        """Test que no se permite saldo negativo"""
        with pytest.raises(ValueError, match="El saldo no puede ser negativo"):
            Account(id="", user_id="user123", balance=-50.0)
    
    def test_account_custom_currency(self):
        """Test crear cuenta con moneda personalizada"""
        account = Account(id="", user_id="user123", balance=0.0, currency="EUR")
        assert account.currency == "EUR"


class TestTransaction:
    """Tests para el modelo Transaction"""
    
    def test_create_deposit_transaction(self):
        """Test crear transacción de depósito"""
        transaction = Transaction(
            id="",
            from_account_id=None,
            to_account_id="acc123",
            amount=100.0,
            transaction_type=TransactionType.DEPOSIT,
            status=TransactionStatus.COMPLETED,
            description="Depósito inicial"
        )
        assert transaction.to_account_id == "acc123"
        assert transaction.from_account_id is None
        assert transaction.amount == 100.0
        assert transaction.transaction_type == TransactionType.DEPOSIT
        assert transaction.status == TransactionStatus.COMPLETED
        assert transaction.id != ""
    
    def test_transaction_zero_amount(self):
        """Test que no se permite monto cero"""
        with pytest.raises(ValueError, match="El monto debe ser mayor a cero"):
            Transaction(
                id="",
                from_account_id="acc123",
                to_account_id="acc456",
                amount=0.0,
                transaction_type=TransactionType.TRANSFER,
                status=TransactionStatus.PENDING
            )
    
    def test_transaction_negative_amount(self):
        """Test que no se permite monto negativo"""
        with pytest.raises(ValueError, match="El monto debe ser mayor a cero"):
            Transaction(
                id="",
                from_account_id="acc123",
                to_account_id="acc456",
                amount=-50.0,
                transaction_type=TransactionType.TRANSFER,
                status=TransactionStatus.PENDING
            )
