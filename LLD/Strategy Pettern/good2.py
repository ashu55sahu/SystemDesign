from abc import ABC, abstractmethod


# 1. THE INTERFACE (Contract)
# Defines WHAT every payment method must do, without saying HOW.
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> bool:
        pass


# 2. CONCRETE IMPLEMENTATIONS
# Each class fulfills the contract in its own way.
class UPIPayment(PaymentStrategy):
    def __init__(self, upi_id: str):
        self.upi_id = upi_id

    def pay(self, amount: float) -> bool:
        print(f"Processing ₹{amount:.2f} via UPI ({self.upi_id})...")
        return True


class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number: str):
        self.card_number = card_number

    def pay(self, amount: float) -> bool:
        masked = f"****-{self.card_number[-4:]}"
        print(f"Charging ₹{amount:.2f} to Credit Card ({masked})...")
        return True


class WalletPayment(PaymentStrategy):
    def __init__(self, balance: float):
        self.balance = balance

    def pay(self, amount: float) -> bool:
        if self.balance >= amount:
            self.balance -= amount
            print(f"Paid ₹{amount:.2f} via Wallet. Remaining balance: ₹{self.balance:.2f}")
            return True
        print("Insufficient wallet balance!")
        return False


# 3. THE CONTEXT (Client Code)
# Depends ONLY on the PaymentStrategy interface, never on concrete classes.
class CheckoutService:
    def __init__(self, payment_strategy: PaymentStrategy):
        self._payment_strategy = payment_strategy

    def set_payment_method(self, payment_strategy: PaymentStrategy) -> None:
        self._payment_strategy = payment_strategy

    def process_order(self, order_amount: float) -> None:
        if self._payment_strategy.pay(order_amount):
            print("Order confirmed!")
        else:
            print("Order failed.")


# 4. USAGE IN ACTION
if __name__ == "__main__":
    # Start checkout with UPI
    upi = UPIPayment("rahul@okaxis")
    checkout = CheckoutService(upi)
    checkout.process_order(1200.00)

    # Swap to Credit Card at runtime without changing CheckoutService
    card = CreditCardPayment("4111222233334444")
    checkout.set_payment_method(card)
    checkout.process_order(3500.50)

    # Swap to Wallet
    wallet = WalletPayment(balance=500.00)
    checkout.set_payment_method(wallet)
    checkout.process_order(800.00)