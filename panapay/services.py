"""
Servicios de negocio para PanaPay
"""

from datetime import datetime
from typing import Dict, List, Optional
from .models import Account, Transaction, TransactionType, TransactionStatus, User


class PaymentService:
    """Servicio principal de pagos"""
    
    def __init__(self):
        self.users: Dict[str, User] = {}
        self.accounts: Dict[str, Account] = {}
        self.transactions: Dict[str, Transaction] = {}
    
    def create_user(self, name: str, email: str, phone: str) -> User:
        """Crear un nuevo usuario"""
        user = User(id="", name=name, email=email, phone=phone)
        self.users[user.id] = user
        return user
    
    def create_account(self, user_id: str, initial_balance: float = 0.0, currency: str = "USD") -> Account:
        """Crear una cuenta para un usuario"""
        if user_id not in self.users:
            raise ValueError("Usuario no encontrado")
        
        account = Account(
            id="",
            user_id=user_id,
            balance=initial_balance,
            currency=currency
        )
        self.accounts[account.id] = account
        return account
    
    def deposit(self, account_id: str, amount: float, description: str = "") -> Transaction:
        """Depositar dinero en una cuenta"""
        if account_id not in self.accounts:
            raise ValueError("Cuenta no encontrada")
        
        account = self.accounts[account_id]
        if not account.is_active:
            raise ValueError("La cuenta no está activa")
        
        transaction = Transaction(
            id="",
            from_account_id=None,
            to_account_id=account_id,
            amount=amount,
            transaction_type=TransactionType.DEPOSIT,
            status=TransactionStatus.PENDING,
            description=description
        )
        
        # Procesar depósito
        account.balance += amount
        transaction.status = TransactionStatus.COMPLETED
        transaction.completed_at = datetime.now()
        
        self.transactions[transaction.id] = transaction
        return transaction
    
    def withdraw(self, account_id: str, amount: float, description: str = "") -> Transaction:
        """Retirar dinero de una cuenta"""
        if account_id not in self.accounts:
            raise ValueError("Cuenta no encontrada")
        
        account = self.accounts[account_id]
        if not account.is_active:
            raise ValueError("La cuenta no está activa")
        
        if account.balance < amount:
            raise ValueError("Saldo insuficiente")
        
        transaction = Transaction(
            id="",
            from_account_id=account_id,
            to_account_id=None,
            amount=amount,
            transaction_type=TransactionType.WITHDRAWAL,
            status=TransactionStatus.PENDING,
            description=description
        )
        
        # Procesar retiro
        account.balance -= amount
        transaction.status = TransactionStatus.COMPLETED
        transaction.completed_at = datetime.now()
        
        self.transactions[transaction.id] = transaction
        return transaction
    
    def transfer(self, from_account_id: str, to_account_id: str, amount: float, description: str = "") -> Transaction:
        """Transferir dinero entre cuentas"""
        if from_account_id not in self.accounts:
            raise ValueError("Cuenta de origen no encontrada")
        if to_account_id not in self.accounts:
            raise ValueError("Cuenta de destino no encontrada")
        
        from_account = self.accounts[from_account_id]
        to_account = self.accounts[to_account_id]
        
        if not from_account.is_active:
            raise ValueError("La cuenta de origen no está activa")
        if not to_account.is_active:
            raise ValueError("La cuenta de destino no está activa")
        
        if from_account.balance < amount:
            raise ValueError("Saldo insuficiente")
        
        if from_account.currency != to_account.currency:
            raise ValueError("Las cuentas deben tener la misma moneda")
        
        transaction = Transaction(
            id="",
            from_account_id=from_account_id,
            to_account_id=to_account_id,
            amount=amount,
            transaction_type=TransactionType.TRANSFER,
            status=TransactionStatus.PENDING,
            description=description
        )
        
        # Procesar transferencia
        from_account.balance -= amount
        to_account.balance += amount
        transaction.status = TransactionStatus.COMPLETED
        transaction.completed_at = datetime.now()
        
        self.transactions[transaction.id] = transaction
        return transaction
    
    def get_account_balance(self, account_id: str) -> float:
        """Obtener el saldo de una cuenta"""
        if account_id not in self.accounts:
            raise ValueError("Cuenta no encontrada")
        return self.accounts[account_id].balance
    
    def get_account_transactions(self, account_id: str) -> List[Transaction]:
        """Obtener todas las transacciones de una cuenta"""
        if account_id not in self.accounts:
            raise ValueError("Cuenta no encontrada")
        
        return [
            transaction for transaction in self.transactions.values()
            if transaction.from_account_id == account_id or transaction.to_account_id == account_id
        ]
    
    def get_user_accounts(self, user_id: str) -> List[Account]:
        """Obtener todas las cuentas de un usuario"""
        if user_id not in self.users:
            raise ValueError("Usuario no encontrado")
        
        return [
            account for account in self.accounts.values()
            if account.user_id == user_id
        ]
