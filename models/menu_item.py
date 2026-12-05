class MenuItem:

    def __init__(
            self,
            item_id,
            name,
            price,
            category,
            hot_available,
            iced_available,
            availability
    ):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.category = category
        self.hot_available = hot_available
        self.iced_available = iced_available
        self.availability = availability

    def set_availability(self, availability):
        self.availability = availability

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"