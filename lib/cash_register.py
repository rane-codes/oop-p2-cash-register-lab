class CashRegister:
    """Simulates a cash register for an e-commerce site."""

    def __init__(self, discount=0):
        # Start with a safe default, then let the property setter validate
        # the value the user passed in.
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """Percentage (0-100) taken off the total by apply_discount()."""
        return self._discount

    @discount.setter
    def discount(self, value):
        # Must be an integer between 0 and 100 inclusive.
        # bool is a subclass of int in Python, so exclude it explicitly.
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """Add an item to the register and record the transaction."""
        self.total += price * quantity
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """Take the discount percentage off the current total."""
        if self.discount == 0:
            print("There is no discount to apply.")
            return
        self.total = int(self.total * (100 - self.discount) / 100)
        print(f"After the discount, the total comes to ${self.total}.")

    def void_last_transaction(self):
        """Undo the most recent add_item() call."""
        if not self.previous_transactions:
            print("There are no transactions to void.")
            return
        last = self.previous_transactions.pop()
        # Reverse the price and remove the items that transaction added.
        self.total -= last["price"] * last["quantity"]
        for _ in range(last["quantity"]):
            self.items.remove(last["item"])