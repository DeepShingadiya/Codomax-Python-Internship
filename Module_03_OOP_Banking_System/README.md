# Module 03 — Object-Oriented Python: Banking System

A terminal-based banking practice application using classes, objects, constructors, methods, encapsulation, inheritance, abstraction and polymorphism.

## Run
```bash
python banking_system.py
```
## Features
- Account creation with opening deposit
- Deposit and withdrawal validation
- Balance lookup and transaction history
- Persistent local account storage in `accounts.json`
- Abstract base class `Account` and concrete `SavingsAccount`

## Concepts
- **Class/object:** `Account`, `SavingsAccount`, and `BankingSystem`
- **Constructor:** `__init__`
- **Encapsulation:** balance and account fields stored as protected attributes
- **Inheritance:** `SavingsAccount` inherits `Account`
- **Abstraction:** abstract `withdraw` contract
- **Polymorphism:** withdrawal implementation provided by the concrete account class

> This is a learning demo only, not a real banking application. Do not use it for real funds or sensitive financial information.
