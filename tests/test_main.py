import pytest
from src.main import Product, Category


class TestProduct:
    def test_product_init(self):
        """Проверка инициализации продукта."""
        product = Product("Test", "Description", 100.0, 10)
        assert product.name == "Test"
        assert product.description == "Description"
        assert product.price == 100.0
        assert product.quantity == 10

    def test_price_getter_setter(self):
        """Проверка геттера и сеттера цены."""
        product = Product("Test", "Desc", 100.0, 5)

        assert product.price == 100.0

        product.price = 150.0
        assert product.price == 150.0

        product.price = -50.0
        assert product.price == 150.0

    def test_price_zero_validation(self, capsys):
        """Проверка валидации нулевой цены."""
        product = Product("Test", "Desc", 100.0, 5)
        product.price = 0
        captured = capsys.readouterr()
        expected = "Цена не должна быть нулевая или отрицательная"
        assert expected in captured.out
        assert product.price == 100.0

    def test_new_product_classmethod(self):
        """Проверка класс-метода создания продукта."""
        product_data = {
            'name': 'New Product',
            'description': 'New Description',
            'price': 200.0,
            'quantity': 15
        }

        product = Product.new_product(product_data)
        assert isinstance(product, Product)
        assert product.name == 'New Product'
        assert product.description == 'New Description'
        assert product.price == 200.0
        assert product.quantity == 15


class TestCategory:
    def test_category_init(self):
        """Проверка инициализации категории."""
        Category.category_count = 0
        Category.product_count = 0

        product = Product("Test", "Desc", 100.0, 5)
        category = Category("Category", "Description", [product])

        assert category.name == "Category"
        assert category.description == "Description"
        assert len(category.products_list) == 1
        assert category.products_list[0].name == "Test"

    def test_private_products_attribute(self):
        """Проверка приватности атрибута продуктов."""
        Category.category_count = 0
        Category.product_count = 0

        category = Category("Test", "Desc", [])
        assert hasattr(category, 'products')
        assert hasattr(category, '_Category__products')

    def test_add_product(self):
        """Проверка добавления продукта."""
        Category.category_count = 0
        Category.product_count = 0

        category = Category("Test", "Desc", [])
        product = Product("Test", "Desc", 100.0, 5)

        assert len(category.products_list) == 0

        category.add_product(product)
        assert len(category.products_list) == 1
        assert category.products_list[0].name == "Test"

    def test_products_getter(self):
        """Проверка геттера для продуктов."""
        Category.category_count = 0
        Category.product_count = 0

        product1 = Product("Product1", "Desc1", 100.0, 10)
        product2 = Product("Product2", "Desc2", 200.0, 5)

        category = Category("Test", "Desc", [product1, product2])

        products_string = category.products
        assert isinstance(products_string, str)
        assert "Product1, 100.0 руб. Остаток: 10 шт." in products_string
        assert "Product2, 200.0 руб. Остаток: 5 шт." in products_string

    def test_product_count_increment(self):
        """Проверка увеличения счетчика товаров."""
        Category.category_count = 0
        Category.product_count = 0

        product1 = Product("P1", "Desc", 100.0, 5)
        product2 = Product("P2", "Desc", 200.0, 3)

        category = Category("Cat1", "Desc", [product1])
        assert Category.product_count == 1

        category.add_product(product2)
        assert Category.product_count == 2

    def test_category_count_increment(self):
        """Проверка увеличения счетчика категорий."""
        Category.category_count = 0
        Category.product_count = 0

        category1 = Category("Cat1", "Desc", [])
        assert Category.category_count == 1
        assert category1.name == "Cat1"

        category2 = Category("Cat2", "Desc", [])
        assert Category.category_count == 2
        assert category2.name == "Cat2"


# Тесты для ДЗ 15.1
def test_product_str():
    """Проверка строкового представления продукта."""
    product = Product("Телефон", "Смартфон", 50000.0, 10)
    expected = "Телефон, 50000.0 руб. Остаток: 10 шт."
    assert str(product) == expected


def test_product_addition():
    """Проверка сложения продуктов."""
    product1 = Product("Товар1", "Описание", 100.0, 10)
    product2 = Product("Товар2", "Описание", 200.0, 5)
    total = product1 + product2
    assert total == 2000.0


def test_product_addition_type_error():
    """Проверка ошибки при сложении с неправильным типом."""
    product = Product("Тест", "Описание", 100.0, 5)
    with pytest.raises(TypeError):
        _ = product + "не продукт"


def test_category_str():
    """Проверка строкового представления категории."""
    Category.category_count = 0
    Category.product_count = 0

    product1 = Product("Товар1", "Описание", 100.0, 10)
    product2 = Product("Товар2", "Описание", 200.0, 5)
    category = Category("Категория", "Описание", [product1, product2])

    expected = "Категория, количество продуктов: 15 шт."
    assert str(category) == expected


def test_category_str_empty():
    """Проверка строкового представления пустой категории."""
    Category.category_count = 0
    Category.product_count = 0

    category = Category("Пустая", "Нет товаров", [])
    expected = "Пустая, количество продуктов: 0 шт."
    assert str(category) == expected


def test_products_getter_uses_str():
    """Проверка что геттер products использует __str__."""
    Category.category_count = 0
    Category.product_count = 0

    product = Product("Тест", "Описание", 100.0, 5)
    category = Category("Категория", "Описание", [product])

    products_string = category.products
    expected = "Тест, 100.0 руб. Остаток: 5 шт."
    assert products_string == expected


def test_product_addition_same_product():
    """Проверка сложения одинаковых продуктов."""
    product1 = Product("Товар", "Описание", 150.0, 3)
    product2 = Product("Товар", "Описание", 150.0, 2)
    total = product1 + product2
    assert total == 750.0


def test_product_str_with_zero_quantity():
    """Проверка строкового представления с нулевым количеством."""
    product = Product("Товар", "Описание", 100.0, 0)
    expected = "Товар, 100.0 руб. Остаток: 0 шт."
    assert str(product) == expected


def test_product_repr():
    """Проверка repr продукта."""
    product = Product("Test", "Desc", 100.0, 5)
    repr_str = repr(product)
    assert "Product" in repr_str
    assert "Test" in repr_str
    assert "100.0" in repr_str


def test_category_repr():
    """Проверка repr категории."""
    Category.category_count = 0
    Category.product_count = 0

    category = Category("Test", "Desc", [])
    repr_str = repr(category)
    assert "Category" in repr_str
    assert "Test" in repr_str
