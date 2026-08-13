class ProductModel:
    def __init__(self, product_id: int, name: str, product_number: str, list_price: float):
        self.product_id = product_id
        self.name = name
        self.product_number = product_number
        self.list_price = float(list_price) if list_price else 0.0

    def to_dict(self) -> dict:
        return {
            "id": self.product_id,
            "name": self.name,
            "product_number": self.product_number,
            "list_price": self.list_price
        }

    def __repr__(self):
        return f"<ProductModel(id={self.product_id}, name='{self.name}', price={self.list_price})>"