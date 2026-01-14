from src.main import Product, Category


class TestProduct:
    def test_product_init(self):
        """Проверка инициализации продукта"""
        product = Product("Test", "Description", 100.0, 10)
        assert product.name == "Test"
        assert product.description == "Description"
        assert product.price == 100.0
        assert product.quantity == 10

    def test_product_attributes_types(self):
        """Проверка типов атрибутов продукта"""
        product = Product("Phone", "Smartphone", 500.0, 5)
        assert isinstance(product.name, str)
        assert isinstance(product.description, str)
        assert isinstance(product.price, float)
        assert isinstance(product.quantity, int)


class TestCategory:
    def test_category_init(self):
        """Проверка инициализации категории"""
        product = Product("Test", "Desc", 100.0, 5)
        category = Category("Category", "Description", [product])

        assert category.name == "Category"
        assert category.description == "Description"
        assert len(category.products) == 1
        assert category.products[0].name == "Test"

    def test_category_count(self):
        """Проверка подсчета категорий"""
        Category.category_count = 0

        product = Product("Test", "Desc", 100.0, 5)
        category1 = Category("Cat1", "Desc", [product])
        assert Category.category_count == 1
        # Используем переменную, чтобы избежать F841
        assert category1.name == "Cat1"

        category2 = Category("Cat2", "Desc", [product])
        assert Category.category_count == 2
        assert category2.name == "Cat2"

    def test_product_count(self):
        """Проверка подсчета товаров"""
        Category.category_count = 0
        Category.product_count = 0

        p1 = Product("P1", "Desc", 100.0, 5)
        p2 = Product("P2", "Desc", 200.0, 3)
        p3 = Product("P3", "Desc", 300.0, 7)

        category1 = Category("Cat1", "Desc", [p1, p2])
        assert Category.product_count == 2
        assert len(category1.products) == 2

        category2 = Category("Cat2", "Desc", [p3])
        assert Category.product_count == 3
        assert category2.products[0].name == "P3"

    def test_category_with_empty_products(self):
        """Категория с пустым списком товаров"""
        category = Category("Empty", "No products", [])
        assert category.products == []
        assert Category.product_count == 0

    def test_category_attributes_types(self):
        """Проверка типов атрибутов категории"""
        category = Category("Test", "Desc", [])
        assert isinstance(category.name, str)
        assert isinstance(category.description, str)
        assert isinstance(category.products, list)


def test_class_attributes():
    """Проверка атрибутов класса Category"""
    assert hasattr(Category, 'category_count')
    assert hasattr(Category, 'product_count')
    assert isinstance(Category.category_count, int)
    assert isinstance(Category.product_count, int)


def test_product_creation_with_special_characters():
    """Создание продукта со специальными символами"""
    product = Product('55" QLED 4K', "Фоновая подсветка", 123000.0, 7)
    assert '55"' in product.name
    assert product.price == 123000.0
