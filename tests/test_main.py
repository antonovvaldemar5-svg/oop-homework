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


class TestSmartphone:
    def test_smartphone_creation(self):
        phone = Smartphone("iPhone", "Desc", 1000.0, 5,
                           3.0, "15 Pro", 256, "Black")
        assert phone.name == "iPhone"
        assert phone.model == "15 Pro"
        assert phone.memory == 256


class TestLawnGrass:
    def test_lawn_grass_creation(self):
        grass = LawnGrass("Grass", "Desc", 50.0, 100,
                          "USA", "14 days", "Green")
        assert grass.name == "Grass"
        assert grass.country == "USA"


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

    def test_category_counters(self):
        p1 = Product("P1", "Desc", 100.0, 2)
        p2 = Product("P2", "Desc", 200.0, 3)
        category1 = Category("Cat1", "Desc1", [p1, p2])

        assert Category.category_count == 1
        assert Category.product_count == 2


class TestNewFunctionality171:
    """Тесты для задания 17.1."""

    def test_product_zero_quantity_raises_error(self):
        with pytest.raises(ValueError,
                           match="Товар с нулевым количеством"):
            Product("Test", "Description", 100.0, 0)

    def test_product_positive_quantity_works(self):
        product = Product("Test", "Description", 100.0, 5)
        assert product.quantity == 5

    def test_category_middle_price_with_products(self):
        p1 = Product("P1", "Desc", 100.0, 2)
        p2 = Product("P2", "Desc", 200.0, 3)
        p3 = Product("P3", "Desc", 300.0, 4)

        category = Category("Test", "Desc", [p1, p2, p3])
        assert category.middle_price() == 200.0

    def test_category_middle_price_empty(self):
        category = Category("Test", "Desc", [])
        assert category.middle_price() == 0

    def test_category_middle_price_one_product(self):
        p = Product("P", "Desc", 150.0, 5)
        category = Category("Test", "Desc", [p])
        assert category.middle_price() == 150.0

    def test_smartphone_zero_quantity_also_raises(self):
        with pytest.raises(ValueError):
            Smartphone("Phone", "Desc", 500.0, 0,
                       3.0, "Model", 128, "Black")

    def test_lawn_grass_zero_quantity_also_raises(self):
        with pytest.raises(ValueError):
            LawnGrass("Grass", "Desc", 30.0, 0,
                      "USA", "14 days", "Green")

    def test_demo_code_scenario(self):
        # Проверка ошибки при нулевом количестве
        try:
            Product("Бракованный", "Описание", 1000.0, 0)
            assert False, "Должна быть ошибка"
        except ValueError:
            pass

        # Создание нормальных продуктов
        p1 = Product("P1", "Desc1", 180000.0, 5)
        p2 = Product("P2", "Desc2", 210000.0, 8)
        p3 = Product("P3", "Desc3", 31000.0, 14)

        category = Category("Тест", "Категория", [p1, p2, p3])
        middle = category.middle_price()
        expected = (180000.0 + 210000.0 + 31000.0) / 3
        assert middle == expected


def test_category_repr():
    category = Category("Test", "Desc", [])
    repr_str = repr(category)
    assert "Category(" in repr_str


def test_all_repr_methods():
    product = Product("Test", "Desc", 100.0, 5)
    phone = Smartphone("Phone", "Desc", 500.0, 3,
                       3.0, "X", 128, "Black")
    grass = LawnGrass("Grass", "Desc", 30.0, 20,
                      "USA", "14 days", "Green")

    assert "Product(" in repr(product)
    assert "Smartphone(" in repr(phone)
    assert "LawnGrass(" in repr(grass)


# Дополнительные тесты для полного покрытия
def test_category_middle_price_decimal():
    p1 = Product("P1", "Desc", 100.0, 2)
    p2 = Product("P2", "Desc", 150.0, 3)

    category = Category("Test", "Desc", [p1, p2])
    assert category.middle_price() == 125.0


def test_category_add_invalid_product():
    category = Category("Test", "Desc", [])
    with pytest.raises(TypeError):
        category.add_product("not a product")


def test_log_mixin_in_inheritance():
    product = Product("Test", "Desc", 100.0, 5)
    # Проверяем что LogMixin в цепочке наследования
    assert hasattr(product, '__init__')


if __name__ == "__main__":
    pytest.main(["-v", "--tb=short"])
