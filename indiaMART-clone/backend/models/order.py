class Order:
    def __init__(self, user_id, product_id, order_date):
        self.user_id = user_id
        self.product_id = product_id
        self.order_date = order_date

    def __repr__(self):
        return f"<Order(user_id={self.user_id}, product_id={self.product_id}, order_date={self.order_date})>"