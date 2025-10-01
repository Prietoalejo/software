"""
Ejemplo de uso de PanaPay
Este script demuestra las funcionalidades básicas del sistema
"""

from panapay.services import PaymentService
from panapay.models import TransactionStatus


def main():
    """Función principal con ejemplos de uso"""
    print("=" * 60)
    print("PanaPay - Sistema de Pagos")
    print("Demostración de funcionalidades")
    print("=" * 60)
    print()
    
    # Crear servicio
    service = PaymentService()
    
    # 1. Crear usuarios
    print("1. Creando usuarios...")
    user1 = service.create_user("Juan Pérez", "juan@example.com", "555-1234")
    user2 = service.create_user("María López", "maria@example.com", "555-5678")
    print(f"   ✓ Usuario creado: {user1.name} (ID: {user1.id[:8]}...)")
    print(f"   ✓ Usuario creado: {user2.name} (ID: {user2.id[:8]}...)")
    print()
    
    # 2. Crear cuentas
    print("2. Creando cuentas...")
    account1 = service.create_account(user1.id, initial_balance=1000.0)
    account2 = service.create_account(user2.id, initial_balance=500.0)
    print(f"   ✓ Cuenta creada para {user1.name}: ${account1.balance} {account1.currency}")
    print(f"   ✓ Cuenta creada para {user2.name}: ${account2.balance} {account2.currency}")
    print()
    
    # 3. Realizar depósito
    print("3. Realizando depósito...")
    deposit = service.deposit(account1.id, 250.0, "Depósito de salario")
    print(f"   ✓ Depósito de ${deposit.amount} realizado")
    print(f"   ✓ Nuevo saldo de {user1.name}: ${service.get_account_balance(account1.id)}")
    print()
    
    # 4. Realizar retiro
    print("4. Realizando retiro...")
    withdrawal = service.withdraw(account2.id, 100.0, "Retiro en cajero")
    print(f"   ✓ Retiro de ${withdrawal.amount} realizado")
    print(f"   ✓ Nuevo saldo de {user2.name}: ${service.get_account_balance(account2.id)}")
    print()
    
    # 5. Realizar transferencia
    print("5. Realizando transferencia...")
    transfer = service.transfer(account1.id, account2.id, 300.0, "Pago de servicio")
    print(f"   ✓ Transferencia de ${transfer.amount} completada")
    print(f"   ✓ Saldo de {user1.name}: ${service.get_account_balance(account1.id)}")
    print(f"   ✓ Saldo de {user2.name}: ${service.get_account_balance(account2.id)}")
    print()
    
    # 6. Ver historial de transacciones
    print("6. Historial de transacciones...")
    transactions1 = service.get_account_transactions(account1.id)
    print(f"   Transacciones de {user1.name}:")
    for i, tx in enumerate(transactions1, 1):
        status_icon = "✓" if tx.status == TransactionStatus.COMPLETED else "✗"
        print(f"   {status_icon} {i}. {tx.transaction_type.value.capitalize()}: ${tx.amount} - {tx.description}")
    print()
    
    transactions2 = service.get_account_transactions(account2.id)
    print(f"   Transacciones de {user2.name}:")
    for i, tx in enumerate(transactions2, 1):
        status_icon = "✓" if tx.status == TransactionStatus.COMPLETED else "✗"
        print(f"   {status_icon} {i}. {tx.transaction_type.value.capitalize()}: ${tx.amount} - {tx.description}")
    print()
    
    # 7. Resumen final
    print("=" * 60)
    print("Resumen Final")
    print("=" * 60)
    print(f"Total de usuarios: {len(service.users)}")
    print(f"Total de cuentas: {len(service.accounts)}")
    print(f"Total de transacciones: {len(service.transactions)}")
    print()
    print(f"Saldo final de {user1.name}: ${service.get_account_balance(account1.id)}")
    print(f"Saldo final de {user2.name}: ${service.get_account_balance(account2.id)}")
    print("=" * 60)


if __name__ == "__main__":
    main()
