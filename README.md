# PanaPay

Sistema de Pagos - Aplicación para la materia de Ingeniería de Software

## Descripción

PanaPay es un sistema de pagos completo que permite gestionar usuarios, cuentas bancarias y realizar transacciones financieras como depósitos, retiros y transferencias entre cuentas.

## Características

- **Gestión de Usuarios**: Crear y administrar usuarios del sistema
- **Gestión de Cuentas**: Crear cuentas bancarias con diferentes monedas
- **Depósitos**: Agregar fondos a las cuentas
- **Retiros**: Retirar fondos de las cuentas (con validación de saldo)
- **Transferencias**: Transferir dinero entre cuentas
- **Historial**: Consultar todas las transacciones de una cuenta
- **Validaciones**: Sistema robusto de validaciones para garantizar la integridad de las operaciones

## Estructura del Proyecto

```
software/
├── panapay/
│   ├── __init__.py       # Inicialización del paquete
│   ├── models.py         # Modelos de datos (User, Account, Transaction)
│   └── services.py       # Lógica de negocio (PaymentService)
├── tests/
│   ├── __init__.py
│   ├── test_models.py    # Tests para los modelos
│   └── test_services.py  # Tests para los servicios
├── example.py            # Ejemplo de uso del sistema
├── requirements.txt      # Dependencias del proyecto
└── README.md            # Documentación
```

## Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/Prietoalejo/software.git
cd software
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Uso

### Ejemplo Básico

Ejecutar el script de ejemplo que demuestra todas las funcionalidades:

```bash
python example.py
```

### Uso Programático

```python
from panapay.services import PaymentService

# Crear servicio
service = PaymentService()

# Crear usuarios
user1 = service.create_user("Juan Pérez", "juan@example.com", "555-1234")
user2 = service.create_user("María López", "maria@example.com", "555-5678")

# Crear cuentas
account1 = service.create_account(user1.id, initial_balance=1000.0)
account2 = service.create_account(user2.id, initial_balance=500.0)

# Realizar depósito
service.deposit(account1.id, 250.0, "Depósito de salario")

# Realizar retiro
service.withdraw(account2.id, 100.0, "Retiro en cajero")

# Realizar transferencia
service.transfer(account1.id, account2.id, 300.0, "Pago de servicio")

# Consultar saldo
balance = service.get_account_balance(account1.id)
print(f"Saldo: ${balance}")

# Ver historial de transacciones
transactions = service.get_account_transactions(account1.id)
for tx in transactions:
    print(f"{tx.transaction_type.value}: ${tx.amount}")
```

## Ejecutar Tests

El proyecto incluye tests completos para todos los componentes:

```bash
pytest tests/ -v
```

Para ver la cobertura de código:

```bash
pytest tests/ --cov=panapay --cov-report=html
```

## Modelos de Datos

### User (Usuario)
- `id`: Identificador único
- `name`: Nombre del usuario
- `email`: Correo electrónico
- `phone`: Número de teléfono
- `created_at`: Fecha de creación

### Account (Cuenta)
- `id`: Identificador único
- `user_id`: ID del usuario propietario
- `balance`: Saldo actual
- `currency`: Moneda (USD, EUR, etc.)
- `is_active`: Estado de la cuenta
- `created_at`: Fecha de creación

### Transaction (Transacción)
- `id`: Identificador único
- `from_account_id`: Cuenta origen (opcional)
- `to_account_id`: Cuenta destino (opcional)
- `amount`: Monto de la transacción
- `transaction_type`: Tipo (DEPOSIT, WITHDRAWAL, TRANSFER)
- `status`: Estado (PENDING, COMPLETED, FAILED, CANCELLED)
- `description`: Descripción de la transacción
- `created_at`: Fecha de creación
- `completed_at`: Fecha de completado

## Validaciones

El sistema incluye las siguientes validaciones:

- ✓ No se permite crear cuentas con saldo negativo
- ✓ No se permite realizar transacciones con montos ≤ 0
- ✓ No se permite retirar más dinero del disponible
- ✓ No se permite transferir entre cuentas con diferentes monedas
- ✓ No se permite operar con cuentas inactivas
- ✓ Validación de existencia de usuarios y cuentas

## Contribuir

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear un Pull Request

## Licencia

Este proyecto es para fines educativos en el contexto de la materia de Ingeniería de Software.

## Autor

PanaPay Team
