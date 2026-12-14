from abc import ABC, abstractmethod				# Abstraction support: ABC and abstractmethod


class Account:				# Class: defines account data and behavior
    total_accounts = 0				# Class variable: shared by every Account object

    def __init__(self, owner: str, balance: float):				# Constructor: initializes a new Account object
        self.owner = owner				# Public instance attribute
        self.__balance = balance				# Encapsulation: private balance attribute
        Account.total_accounts += 1				# Update the shared class-level state

    def deposite(self, amount):				# Instance method: operates on an Account object
        if not self.validate_amount(amount):				# Static method call for validation
            raise ValueError("Amount must be a positive float")
        self.__balance += amount				# Encapsulation: balance changes only through the method
        print(f"Deposited {amount}. New balance: {self.__balance}")

    def withdraw(self, amount):				# Instance method: performs withdrawal behavior
        if self.__balance >= amount:
            self.__balance -= amount				# Encapsulation: private balance mutation
            print(f"Withdrew {amount}. New balance: {self.__balance}")
            return True
        return False

    @staticmethod
    def validate_amount(amount):				# Static method: belongs to Account but needs no instance or class state
        return amount > 0

    def get_balance(self):				# Getter method: controlled access to private balance
        return self.__balance

    @property
    def balance(self):				# Property: exposes balance as a read-only attribute
        return self.__balance				# Encapsulation: controlled access to private state

    @classmethod
    def get_total_accounts(cls):				# Class method: operates on Account or an Account subclass
        return cls.total_accounts				# Accesses class-level state


class Payment(ABC):				# Abstraction: declares a common payment interface
    @abstractmethod
    def pay(self, account: Account, amount):				# Abstract method: subclasses must override it
        pass


class UPIPay(Payment):				# Inheritance: UPIPay inherits the Payment abstraction
    def __init__(self, upi_id: str):				# Constructor: initializes UPI-specific state
        self.upi_id = upi_id

    def pay(self, account: Account, amount):				# Overriding: implements pay() for UPI
        response = account.withdraw(amount)
        if response:
            print(f"Paid {amount} using UPI ID: {self.upi_id}")


class CreditCardPay(Payment):				# Inheritance: CreditCardPay inherits the Payment abstraction
    def __init__(self, card_number: str):				# Constructor: initializes card-specific state
        self.card_number = card_number

    def pay(self, account: Account, amount):				# Overriding: implements pay() for credit cards
        account.withdraw(amount)
        print(f"Paid {amount} using Credit Card: {self.card_number}")


class PaymentProcessor:				# Composition/has-a: processor contains a payment-method object
    def __init__(self, payment_method: Payment):				# Constructor: receives a polymorphic Payment object
        self.__payment_method = payment_method				# Encapsulation: private payment-method reference

    def set_method(self, payment_method: Payment):				# Polymorphism: allows replacing the payment strategy
        self.__payment_method = payment_method

    def get_current_method(self):				# Getter: returns the configured payment strategy
        return self.__payment_method

    def process_payment(self, account: Account, amount):				# Polymorphism: delegates to the active pay() implementation
        self.__payment_method.pay(account, amount)


user1_acc = Account("John Doe", 1000)				# Object: creates an instance of Account
user2_acc = Account("Lily Doe", 3000)				# Object: creates a second Account instance
user1_acc.deposite(500)				# Method call: invokes instance behavior
upi1 = UPIPay('upi@sbi')				# Object: creates a UPI payment implementation
credit1 = CreditCardPay('1234-5678-9012-3456')				# Another object: creates a credit-card implementation
processor1 = PaymentProcessor(upi1)				# Composition: injects a Payment implementation
processor1.process_payment(user1_acc, 11)				# Runtime polymorphism: calls UPIPay.pay() dynamically
print(user1_acc.total_accounts)				# Class-variable access: prints the shared account count