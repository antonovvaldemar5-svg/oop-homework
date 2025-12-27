from abc import ABC, abstractmethod


class LogMixin:
    """Миксин для логирования создания объектов."""

    def __init__(self, *args, **kwargs):  # pragma: no cover
        """Инициализация с логированием создания объекта."""
        super().__init__(*args, **kwargs)
        cls_name = self.__class__.__name__
        print(f"Создан объект {cls_name}: {repr(self)}")


class BaseProduct(ABC):
    """Абстрактный базовый класс для всех продуктов."""

    @abstractmethod
    def __init__(self, name: str, description: str,
                 price: float, quantity: int):  # pragma: no cover
        pass

    @abstractmethod
    def __str__(self):  # pragma: no cover
        pass

    @abstractmethod
    def __repr__(self):  # pragma: no cover
        pass

    @abstractmethod
    def __add__(self, other):  # pragma: no cover
        pass

    @property
    @abstractmethod
    def price(self):  # pragma: no cover
        pass

    @price.setter
    @abstractmethod
    def price(self, value):  # pragma: no cover
        pass

    @classmethod
    @abstractmethod
    def new_product(cls, product_data: dict):  # pragma: no cover
        pass


class Product(BaseProduct, LogMixin):
    """Класс для представления продукта в магазине."""

    def __init__(self, name: str, description: str,
                 price: float, quantity: int):
        self.name = name
        self.description = description
        self.__price = 0.0
        self.quantity = quantity
        self.price = price
        super().__init__(name, description, price, quantity)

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
        name = product_data.get('name', '')
        description = product_data.get('description', '')
        price = product_data.get('price', 0.0)
        quantity = product_data.get('quantity', 0)
        return cls(name, description, price, quantity)

    def __str__(self):
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    def __repr__(self):
        return (f"Product('{self.name}', "
                f"'{self.description[:20]}...', "
                f"{self.__price}, {self.quantity})")

    def __add__(self, other):
        if not isinstance(other, type(self)):
            msg = "Можно складывать только товары одного класса"
            raise TypeError(msg)
        total_self = self.__price * self.quantity
        total_other = other.__price * other.quantity
        return total_self + total_other


class Smartphone(Product):
    """Класс для представления смартфона."""

    def __init__(self, name: str, description: str, price: float,
                 quantity: int, efficiency: float, model: str,
                 memory: int, color: str):
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color

    def __repr__(self):
        return (f"Smartphone('{self.name}', '{self.model}', "
                f"{self.price}, {self.quantity})")


class LawnGrass(Product):
    """Класс для представления газонной травы."""

    def __init__(self, name: str, description: str, price: float,
                 quantity: int, country: str,
                 germination_period: str, color: str):
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color

    def __repr__(self):
        return (f"LawnGrass('{self.name}', '{self.country}', "
                f"{self.price}, {self.quantity})")


class Category:
    """Класс для представления категории товаров."""

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str,
                 products: list):
        self.name = name
        self.description = description
        self.__products = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product):
        if not isinstance(product, Product):
            msg = "Можно добавлять только объекты класса Product "
            msg += "или его наследников"
            raise TypeError(msg)
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self):
        result = ""
        for product in self.__products:
            result += str(product) + "\n"
        return result.rstrip()

    @property
    def products_list(self):
        return self.__products

    def __str__(self):
        total = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total} шт."

    def __repr__(self):  # pragma: no cover
        return f"Category('{self.name}', {len(self.__products)} products)"


# Демо-код не нужно покрывать тестами
if __name__ == "__main__":  # pragma: no cover
    # Демо-код из условия
    product1 = Product("Samsung Galaxy S23 Ultra",
                       "256GB, Серый цвет, 200MP камера",
                       180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space",
                       210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий",
                       31000.0, 14)

    print(product1.name)
    print(product1.description)
    print(product1.price)
    print(product1.quantity)

    print(product2.name)
    print(product2.description)
    print(product2.price)
    print(product2.quantity)

    print(product3.name)
    print(product3.description)
    print(product3.price)
    print(product3.quantity)

    category1 = Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, "
        "но и получения дополнительных функций для удобства жизни",
        [product1, product2, product3]
    )

    print(category1.name == "Смартфоны")
    print(category1.description)
    print(len(category1.products_list))
    print(Category.category_count)
    print(Category.product_count)

    product4 = Product("55\" QLED 4K", "Фоновая подсветка",
                       123000.0, 7)
    category2 = Category(
        "Телевизоры",
        "Современный телевизор, который позволяет наслаждаться "
        "просмотром, станет вашим другом и помощником",
        [product4]
    )

    print(category2.name)
    print(category2.description)
    print(len(category2.products_list))
    print(category2.products)

    print(Category.category_count)
    print(Category.product_count)
