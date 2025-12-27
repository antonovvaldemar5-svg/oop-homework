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
        if quantity == 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")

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

    def middle_price(self):
        """Подсчет среднего ценника всех товаров в категории."""
        try:
            if not self.__products:
                return 0
            total_price = sum(product.price for product in self.__products)
            return total_price / len(self.__products)
        except ZeroDivisionError:
            return 0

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


if __name__ == "__main__":  # pragma: no cover
    # Демо-код из условия задания 17.1
    try:
        product_invalid = Product("Бракованный товар",
                                  "Неверное количество",
                                  1000.0, 0)
    except ValueError as e:
        print("Возникла ошибка ValueError прерывающая работу программы "
              "при попытке добавить продукт с нулевым количеством")
    else:
        print("Не возникла ошибка ValueError при попытке "
              "добавить продукт с нулевым количеством")

    product1 = Product("Samsung Galaxy S23 Ultra",
                       "256GB, Серый цвет, 200MP камера",
                       180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space",
                       210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий",
                       31000.0, 14)

    category1 = Category("Смартфоны", "Категория смартфонов",
                         [product1, product2, product3])

    print(category1.middle_price())

    category_empty = Category("Пустая категория",
                              "Категория без продуктов", [])
    print(category_empty.middle_price())
