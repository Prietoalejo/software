"""
Modelos de datos para PanaPay
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
from enum import Enum
import uuid


class TransactionType(Enum):
    """Tipos de transacciones"""
    DEPOSIT = "deposito"
    WITHDRAWAL = "retiro"
    TRANSFER = "transferencia"


class TransactionStatus(Enum):
    """Estados de transacciones"""
    PENDING = "pendiente"
    COMPLETED = "completada"
    FAILED = "fallida"
    CANCELLED = "cancelada"


@dataclass
class User:
    """Usuario del sistema PanaPay"""
    id: str
    name: str
    email: str
    phone: str
    created_at: datetime = field(default_factory=datetime.now)
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())


@dataclass
class Account:
    """Cuenta bancaria del usuario"""
    id: str
    user_id: str
    balance: float
    currency: str = "USD"
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.now)
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())
        if self.balance < 0:
            raise ValueError("El saldo no puede ser negativo")


@dataclass
class Transaction:
    """Transacción de pago"""
    id: str
    from_account_id: Optional[str]
    to_account_id: Optional[str]
    amount: float
    transaction_type: TransactionType
    status: TransactionStatus
    description: str = ""
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())
        if self.amount <= 0:
            raise ValueError("El monto debe ser mayor a cero")
