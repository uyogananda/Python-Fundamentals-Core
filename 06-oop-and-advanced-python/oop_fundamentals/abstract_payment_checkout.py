from abc import ABC, abstractmethod


class PaymentProcessor(ABC):

    @property
    @abstractmethod
    def provider_name(self):
        pass

    @abstractmethod
    def pay(self, amount):
        pass

class UPIPayment(PaymentProcessor):

    @property
    def provider_name(self):
        return "UPI"

    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")
class CardPayment(PaymentProcessor):

    @property
    def provider_name(self):
        return "Card"

    def pay(self, amount):
        print(f"Paid ₹{amount} using Card")


def checkout(processor, amount):
    print(f"Payment Provider: {processor.provider_name}")
    processor.pay(amount)


upi = UPIPayment()
card = CardPayment()

checkout(upi, 500)
checkout(card, 1000)