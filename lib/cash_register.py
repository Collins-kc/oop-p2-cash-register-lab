#!/usr/bin/env python3


class CashRegister:
    """A cash register for an e-commerce site."""

    def __init__(self, discount=0):
        # Start at 0 so there is always a value, even if the input is invalid
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """Return the percentage discount."""
        return self._discount

    @discount.setter
    def discount(self, value):
        """Accept only whole numbers from 0 to 100."""
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """Add an item to the register and record the transaction."""
        self.total += price * quantity
        # Add the item name once for each unit bought
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """Take the discount percentage off the total."""
        if not self.previous_transactions or self.discount == 0:
            print("There is no discount to apply.")
            return

        rate = (100 - self.discount) / 100
        self.total *= rate
        # Update saved prices so a later void subtracts the right amount
        for transaction in self.previous_transactions:
            transaction["price"] *= rate

        # Show 800 instead of 800.0 for whole amounts
        if self.total == int(self.total):
            amount = int(self.total)
        else:
            amount = round(self.total, 2)
        print(f"After the discount, the total comes to ${amount}.")

    def void_last_transaction(self):
        """Remove the most recent transaction."""
        if not self.previous_transactions:
            return

        last = self.previous_transactions.pop()
        self.total -= last["price"] * last["quantity"]
        # Remove one item name for each unit voided
        for _ in range(last["quantity"]):
            self.items.pop()