class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, new_price: float):
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self.__price = new_price

    @classmethod
    def new_product(cls, product_data: dict):
        return cls(
            name=product_data.get('name', ''),
            description=product_data.get('description', ''),
            price=product_data.get('price', 0.0),
            quantity=product_data.get('quantity', 0)
        )

    def __repr__(self):
        return f"Product(name='{self.name}', price={self.__price}, quantity={self.quantity})"


class Category:
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list):
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def add_product(self, product):
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self):
        result = ""
        for product in self.__products:
            price_str = f"{product.price} руб."
            result += f"{product.name}, {price_str} Остаток: {product.quantity} шт.\n"
        return result.rstrip()

    @property
    def products_list(self):
        return self.__products

    def __repr__(self):
        return f"Category(name='{self.name}', products_count={len(self.__products)})"


if __name__ == "__main__":  # pragma: no cover
    product1 = Product("Телефон", "Смартфон", 50000.0, 10)
    product2 = Product("Ноутбук", "Игровой", 100000.0, 5)

    category = Category("Электроника", "Техника", [product1])

    print("Добавляем продукт в категорию:")
    category.add_product(product2)

    print("\nСписок товаров через геттер:")
    print(category.products)

    print("\nКоличество продуктов в категории:", len(category.products_list))
    print("Общее количество продуктов:", Category.product_count)

    print("\nСоздание продукта через класс-метод:")
    product_data = {
        'name': 'Планшет',
        'description': 'Графический',
        'price': 70000.0,
        'quantity': 8
    }
    product3 = Product.new_product(product_data)
    print(f"Создан: {product3}")

    print("\nПроверка сеттера цены:")
    print("Текущая цена:", product1.price)
    product1.price = 45000.0
    print("Новая цена:", product1.price)

    print("\nПопытка установить отрицательную цену:")
    product1.price = -1000.0
    print("Цена после попытки:", product1.price)
