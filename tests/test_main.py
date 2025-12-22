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

        # Проверяем геттер
        assert product.price == 100.0

        # Меняем цену через сеттер
        product.price = 150.0
        assert product.price == 150.0

        # Пытаемся установить отрицательную цену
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
        product = Product("Test", "Desc", 100.0, 5)
        category = Category("Category", "Description", [product])

        assert category.name == "Category"
        assert category.description == "Description"
        assert len(category.products_list) == 1

    def test_private_products_attribute(self):
        """Проверка приватности атрибута продуктов."""
        category = Category("Test", "Desc", [])

        # Проверяем наличие геттера
        assert hasattr(category, 'products')

        # Проверяем приватный атрибут
        assert hasattr(category, '_Category__products')

    def test_add_product(self):
        """Проверка добавления продукта."""
        category = Category("Test", "Desc", [])
        product = Product("Test", "Desc", 100.0, 5)

        # Изначально пусто
        assert len(category.products_list) == 0

        # Добавляем продукт
        category.add_product(product)
        assert len(category.products_list) == 1
        assert category.products_list[0].name == "Test"

    def test_products_getter(self):
        """Проверка геттера для продуктов."""
        product1 = Product("Product1", "Desc1", 100.0, 10)
        product2 = Product("Product2", "Desc2", 200.0, 5)

        category = Category("Test", "Desc", [product1, product2])

        products_string = category.products
        assert isinstance(products_string, str)
        assert "Product1, 100.0 руб. Остаток: 10 шт." in products_string
        assert "Product2, 200.0 руб. Остаток: 5 шт." in products_string

    def test_product_count_increment(self):
        """Проверка увеличения счетчика товаров."""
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

        category1 = Category("Cat1", "Desc", [])
        assert Category.category_count == 1
        assert category1.name == "Cat1"

        category2 = Category("Cat2", "Desc", [])
        assert Category.category_count == 2
        assert category2.name == "Cat2"


def test_product_repr():
    """Проверка строкового представления продукта."""
    product = Product("Test", "Desc", 100.0, 5)
    repr_str = repr(product)
    assert "Product" in repr_str
    assert "Test" in repr_str
    assert "100.0" in repr_str


def test_category_repr():
    """Проверка строкового представления категории."""
    category = Category("Test", "Desc", [])
    repr_str = repr(category)
    assert "Category" in repr_str
    assert "Test" in repr_str


def test_product_price_type():
    """Проверка типа цены."""
    product = Product("Test", "Desc", 99.99, 10)
    assert isinstance(product.price, float)


def test_product_quantity_type():
    """Проверка типа количества."""
    product = Product("Test", "Desc", 100.0, 5)
    assert isinstance(product.quantity, int)


def test_empty_category():
    """Проверка пустой категории."""
    category = Category("Empty", "No products", [])
    assert category.products == ""
    assert len(category.products_list) == 0


def test_products_list_getter():
    """Проверка геттера products_list."""
    product = Product("Test", "Desc", 100.0, 5)
    category = Category("Test", "Desc", [product])

    products_list = category.products_list
    assert isinstance(products_list, list)
    assert len(products_list) == 1
    assert products_list[0].name == "Test"
