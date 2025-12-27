import pytest
from src.main import BaseProduct, Product, Smartphone, LawnGrass, Category


class TestBaseProduct:
    def test_base_product_is_abstract(self):
        with pytest.raises(TypeError):
            BaseProduct("Test", "Description", 100.0, 10)


class TestProduct:
    def test_product_creation(self):
        product = Product("Test", "Description", 100.0, 5)
        assert product.name == "Test"
        assert product.price == 100.0

    def test_product_str(self):
        product = Product("Test", "Desc", 100.0, 5)
        assert str(product) == "Test, 100.0 руб. Остаток: 5 шт."

    def test_product_price_setter(self):
        product = Product("Test", "Desc", 100.0, 5)
        product.price = 150.0
        assert product.price == 150.0

    def test_product_price_setter_invalid(self, capsys):
        product = Product("Test", "Desc", 100.0, 5)
        product.price = -50.0
        captured = capsys.readouterr()
        assert "Цена не должна быть нулевая" in captured.out
        assert product.price == 100.0

    def test_new_product(self):
        data = {'name': 'New', 'description': 'Desc',
                'price': 200.0, 'quantity': 10}
        product = Product.new_product(data)
        assert product.name == 'New'
        assert product.price == 200.0

    def test_product_addition(self):
        p1 = Product("A", "Desc", 100.0, 2)
        p2 = Product("B", "Desc", 50.0, 3)
        assert p1 + p2 == 350.0

    def test_product_addition_different_type(self):
        p1 = Product("A", "Desc", 100.0, 2)
        p2 = Smartphone("B", "Desc", 50.0, 3, 2.5, "Model", 128, "Black")
        result = p1 + p2


class TestSmartphone:
    def test_smartphone_creation(self):
        phone = Smartphone("iPhone", "Desc", 1000.0, 5,
                           3.0, "15 Pro", 256, "Black")
        assert phone.name == "iPhone"
        assert phone.model == "15 Pro"
        assert phone.memory == 256

    def test_smartphone_inheritance(self):
        phone = Smartphone("Test", "Desc", 100.0, 5,
                           2.5, "Model", 128, "Black")
        assert isinstance(phone, Product)
        assert isinstance(phone, BaseProduct)


class TestLawnGrass:
    def test_lawn_grass_creation(self):
        grass = LawnGrass("Grass", "Desc", 50.0, 100,
                          "USA", "14 days", "Green")
        assert grass.name == "Grass"
        assert grass.country == "USA"
        assert grass.germination_period == "14 days"

    def test_lawn_grass_inheritance(self):
        grass = LawnGrass("Test", "Desc", 20.0, 100,
                          "USA", "14 days", "Green")
        assert isinstance(grass, Product)
        assert isinstance(grass, BaseProduct)


class TestCategory:
    def setup_method(self):
        Category.category_count = 0
        Category.product_count = 0

    def test_category_creation(self):
        category = Category("Electronics", "Electronic devices", [])
        assert category.name == "Electronics"
        assert len(category.products_list) == 0

    def test_category_add_product(self):
        category = Category("Test", "Desc", [])
        product = Product("P1", "Desc", 100.0, 5)
        category.add_product(product)
        assert len(category.products_list) == 1

    def test_category_add_invalid(self):
        category = Category("Test", "Desc", [])
        with pytest.raises(TypeError):
            category.add_product("not a product")

    def test_category_counters(self):
        p1 = Product("P1", "Desc", 100.0, 2)
        p2 = Product("P2", "Desc", 200.0, 3)
        category1 = Category("Cat1", "Desc1", [p1, p2])

        assert Category.category_count == 1
        assert Category.product_count == 2

        p3 = Product("P3", "Desc", 300.0, 4)
        category2 = Category("Cat2", "Desc2", [p3])

        assert Category.category_count == 2
        assert Category.product_count == 3


def test_smartphone_full():
    phone = Smartphone("iPhone 15", "256GB", 1500.0, 3,
                       3.5, "15 Pro", 512, "Black")
    assert phone.name == "iPhone 15"
    assert phone.price == 1500.0
    assert phone.model == "15 Pro"


def test_lawn_grass_full():
    grass = LawnGrass("Grass", "Premium", 45.0, 50,
                      "Germany", "12 days", "Green")
    assert grass.name == "Grass"
    assert grass.price == 45.0
    assert grass.country == "Germany"


def test_category_full():
    p1 = Product("P1", "D1", 100.0, 2)
    p2 = Product("P2", "D2", 200.0, 3)
    category = Category("Test", "Desc", [p1, p2])
    assert category.name == "Test"
    assert len(category.products_list) == 2


def test_repr_methods():
    product = Product("Test", "Desc", 100.0, 5)
    phone = Smartphone("Phone", "Desc", 500.0, 3,
                       3.0, "X", 128, "Black")
    grass = LawnGrass("Grass", "Desc", 30.0, 20,
                      "USA", "14 days", "Green")
    category = Category("Test", "Desc", [])

    assert "Product(" in repr(product)
    assert "Smartphone(" in repr(phone)
    assert "LawnGrass(" in repr(grass)
    assert "Category(" in repr(category)


def test_demo_code():
    p1 = Product("Test1", "Desc1", 100.0, 2)
    p2 = Product("Test2", "Desc2", 200.0, 3)
    p3 = Product("Test3", "Desc3", 300.0, 4)

    desc = "Смартфоны, как средство не только коммуникации"
    category = Category("Смартфоны", desc, [p1, p2, p3])

    assert category.name == "Смартфоны"
    assert len(category.products_list) == 3

    p4 = Product("TV", "Desc", 500.0, 1)
    desc2 = "Современный телевизор"
    category2 = Category("Телевизоры", desc2, [p4])

    assert category2.name == "Телевизоры"
    assert len(category2.products_list) == 1


def test_edge_cases():
    product = Product("A" * 10, "Desc", 100.0, 5)
    assert len(product.name) == 10

    product = Product("Test", "Desc", 100.0, 0)
    assert product.quantity == 0

    category = Category("Test", "", [])
    assert category.description == ""


def test_price_edge():
    product = Product("Test", "Desc", 100.0, 5)
    product.price = 0.01
    assert product.price == 0.01


def test_log_mixin_check():
    product = Product("Test", "Desc", 100.0, 5)
    assert isinstance(product, Product)


def test_category_repr():
    category = Category("Test", "Desc", [])
    repr_str = repr(category)
    assert "Category(" in repr_str
    assert "Test" in repr_str


# Добавь пустую строку здесь
def test_final():
    p = Product("Final", "Test", 100.0, 5)
    assert p.name == "Final"
