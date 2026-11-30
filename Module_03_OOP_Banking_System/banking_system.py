from abc import ABC, abstractmethod
from datetime import datetime
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("accounts.json")

class Account(ABC):
    def __init__(self, account_number, holder_name, balance=0):
        self._account_number = str(account_number)
        self._holder_name = holder_name
        self._balance = float(balance)
        self._transactions = []

    @property
    def account_number(self): return self._account_number
    @property
    def holder_name(self): return self._holder_name
    @property
    def balance(self): return self._balance
    @property
    def transactions(self): return list(self._transactions)

    def _record(self, kind, amount, note=""):
        self._transactions.append({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "type": kind, "amount": round(float(amount), 2),
            "balance": round(self._balance, 2), "note": note
        })

    def deposit(self, amount):
        amount = float(amount)
        if amount <= 0: raise ValueError("Deposit must be greater than zero.")
        self._balance += amount
        self._record("Deposit", amount)
        return self._balance

    @abstractmethod
    def withdraw(self, amount): pass

    def history(self):
        return self.transactions

class SavingsAccount(Account):
    def withdraw(self, amount):
        amount = float(amount)
        if amount <= 0: raise ValueError("Withdrawal must be greater than zero.")
        if amount > self._balance: raise ValueError("Insufficient balance.")
        self._balance -= amount
        self._record("Withdrawal", amount)
        return self._balance

class BankingSystem:
    def __init__(self):
        self.accounts = {}
        self.load()

    def create_account(self, name, initial=0):
        if not name.strip(): raise ValueError("Account holder name cannot be empty.")
        if initial < 0: raise ValueError("Initial balance cannot be negative.")
        number = str(100000 + len(self.accounts) + 1)
        while number in self.accounts: number = str(int(number)+1)
        account = SavingsAccount(number, name.strip(), initial)
        if initial: account._record("Opening Deposit", initial)
        self.accounts[number] = account
        self.save()
        return account

    def get_account(self, number):
        account = self.accounts.get(str(number))
        if not account: raise KeyError("Account not found.")
        return account

    def save(self):
        payload = {}
        for n, a in self.accounts.items():
            payload[n] = {"holder":a.holder_name,"balance":a.balance,"transactions":a.transactions}
        DATA_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def load(self):
        if not DATA_FILE.exists(): return
        try:
            payload=json.loads(DATA_FILE.read_text(encoding="utf-8"))
            for n, item in payload.items():
                a=SavingsAccount(n,item["holder"],item["balance"])
                a._transactions=item.get("transactions",[])
                self.accounts[n]=a
        except (json.JSONDecodeError, KeyError, TypeError):
            print("Existing account data could not be loaded; starting with an empty store.")

    def deposit(self, number, amount):
        a=self.get_account(number); a.deposit(amount); self.save(); return a.balance
    def withdraw(self, number, amount):
        a=self.get_account(number); a.withdraw(amount); self.save(); return a.balance

def main():
    bank=BankingSystem()
    while True:
        print("\\n=== Python Banking System ===\\n1. Create account\\n2. Deposit\\n3. Withdraw\\n4. Balance\\n5. Transaction history\\n6. List accounts\\n0. Exit")
        choice=input("Select: ").strip()
        try:
            if choice=="1":
                name=input("Holder name: "); amount=float(input("Opening deposit: "))
                a=bank.create_account(name,amount); print("Created account:",a.account_number)
            elif choice=="2":
                n=input("Account number: "); amt=float(input("Deposit amount: "))
                print("New balance:",bank.deposit(n,amt))
            elif choice=="3":
                n=input("Account number: "); amt=float(input("Withdrawal amount: "))
                print("New balance:",bank.withdraw(n,amt))
            elif choice=="4":
                a=bank.get_account(input("Account number: ")); print(f"{a.holder_name} | Balance: ₹{a.balance:.2f}")
            elif choice=="5":
                a=bank.get_account(input("Account number: "))
                for t in a.history(): print(t)
            elif choice=="6":
                for a in bank.accounts.values(): print(a.account_number,a.holder_name,f"₹{a.balance:.2f}")
            elif choice=="0": break
            else: print("Invalid option.")
        except (ValueError, KeyError) as e: print("Error:",e)
if __name__=="__main__": main()
