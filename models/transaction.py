class Transaction:

    def __init__(self, order):
        self.transaction_id = None
        self.order = order
        self.amount = order.total

    