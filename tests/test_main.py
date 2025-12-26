import pytest
from src.main import Product, Smartphone, LawnGrass, Category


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

    def test_product_str(self):
        """Проверка строкового представления продукта."""
        product = Product("Телефон", "Смартфон", 50000.0, 10)
        expected = "Телефон, 50000.0 руб. Остаток: 10 шт."
        assert str(product) == expected

    def test_product_addition(self):
        """Проверка сложения продуктов."""
        product1 = Product("Товар1", "Описание", 100.0, 10)
        product2 = Product("Товар2", "Описание", 200.0, 5)
        total = product1 + product2
        assert total == 2000.0

    def test_product_addition_type_error(self):
        """Ошибка при сложении с неправильным типом."""
        product = Product("Тест", "Описание", 100.0, 5)
        with pytest.raises(TypeError):
            _ = product + "не продукт"


class TestSmartphone:
    def test_smartphone_creation(self):
        """Проверка создания смартфона."""
        phone = Smartphone(
            "iPhone", "Смартфон", 100000.0, 10,
            3.5, "15 Pro", 256, "Черный"
        )

        assert phone.name == "iPhone"
        assert phone.price == 100000.0
        assert phone.quantity == 10
        assert phone.efficiency == 3.5
        assert phone.model == "15 Pro"
        assert phone.memory == 256
        assert phone.color == "Черный"
        assert isinstance(phone, Product)

    def test_smartphone_str(self):
        """Проверка строкового представления смартфона."""
        phone = Smartphone(
            "iPhone", "Смартфон", 100000.0, 5,
            3.5, "15 Pro", 256, "Черный"
        )
        expected = "iPhone, 100000.0 руб. Остаток: 5 шт."
        assert str(phone) == expected

    def test_smartphone_addition(self):
        """Сложение смартфонов."""
        phone1 = Smartphone("P1", "", 100000.0, 2,
                            3.0, "M1", 128, "Черный")
        phone2 = Smartphone("P2", "", 80000.0, 3,
                            3.5, "M2", 256, "Белый")

        total = phone1 + phone2
        assert total == 440000.0


class TestLawnGrass:
    def test_lawn_grass_creation(self):
        """Проверка создания травы газонной."""
        grass = LawnGrass(
            "Трава", "Газонная", 5000.0, 100,
            "Германия", "14 дней", "Зеленый"
        )

        assert grass.name == "Трава"
        assert grass.price == 5000.0
        assert grass.quantity == 100
        assert grass.country == "Германия"
        assert grass.germination_period == "14 дней"
        assert grass.color == "Зеленый"
        assert isinstance(grass, Product)

    def test_lawn_grass_str(self):
        """Проверка строкового представления травы."""
        grass = LawnGrass(
            "Трава", "Газонная", 5000.0, 50,
            "Россия", "7 дней", "Зеленый"
        )
        expected = "Трава, 5000.0 руб. Остаток: 50 шт."
        assert str(grass) == expected

    def test_lawn_grass_addition(self):
        """Сложение травы газонной."""
        grass1 = LawnGrass("G1", "", 5000.0, 10,
                           "Россия", "7 дней", "Зеленый")
        grass2 = LawnGrass("G2", "", 4500.0, 15,
                           "США", "5 дней", "Темно-зеленый")

        total = grass1 + grass2
        assert total == 5000.0 * 10 + 4500.0 * 15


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

    def test_add_product(self):
        """Проверка добавления продукта в категорию."""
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

    def test_category_str(self):
        """Проверка строкового представления категории."""
        Category.category_count = 0
        Category.product_count = 0

        product1 = Product("Товар1", "Описание", 100.0, 10)
        product2 = Product("Товар2", "Описание", 200.0, 5)
        category = Category("Категория", "Описание", [product1, product2])

        expected = "Категория, количество продуктов: 15 шт."
        assert str(category) == expected

    def test_category_str_empty(self):
        """Проверка строкового представления пустой категории."""
        Category.category_count = 0
        Category.product_count = 0

        category = Category("Пустая", "Нет товаров", [])
        expected = "Пустая, количество продуктов: 0 шт."
        assert str(category) == expected

    def test_add_product_invalid(self):
        """Ошибка при добавлении не-продукта в категорию."""
        Category.category_count = 0
        Category.product_count = 0

        category = Category("Test", "Desc", [])

        with pytest.raises(TypeError):
            category.add_product("не продукт")

    def test_add_product_child_classes(self):
        """Добавление объектов классов-наследников."""
        Category.category_count = 0
        Category.product_count = 0

        category = Category("Test", "Desc", [])

        phone = Smartphone("Phone", "", 100000.0, 1,
                           3.0, "M1", 128, "Черный")
        grass = LawnGrass("Grass", "", 5000.0, 10,
                          "Германия", "14 дней", "Зеленый")
        regular = Product("Regular", "", 1000.0, 5)

        category.add_product(phone)
        category.add_product(grass)
        category.add_product(regular)

        assert len(category.products_list) == 3


def test_addition_different_classes_error():
    """Ошибка при сложении разных классов."""
    phone = Smartphone("Phone", "", 100000.0, 1,
                       3.0, "M1", 128, "Черный")
    grass = LawnGrass("Grass", "", 5000.0, 10,
                      "Германия", "14 дней", "Зеленый")

    with pytest.raises(TypeError):
        phone + grass


def test_inheritance_chain():
    """Проверка цепочки наследования."""
    phone = Smartphone("Test", "", 1000.0, 1,
                       3.0, "M1", 128, "Черный")
    grass = LawnGrass("Test", "", 1000.0, 1,
                      "Страна", "10 дней", "Зеленый")

    assert isinstance(phone, Product)
    assert isinstance(grass, Product)
    assert issubclass(Smartphone, Product)
    assert issubclass(LawnGrass, Product)


def test_product_repr():
    """Проверка repr продукта."""
    product = Product("Test", "Desc", 100.0, 5)
    repr_str = repr(product)
    assert "Product" in repr_str
    assert "Test" in repr_str
    assert "100.0" in repr_str


def test_smartphone_repr():
    """Проверка repr смартфона."""
    phone = Smartphone("iPhone", "", 100000.0, 1,
                       3.0, "15", 256, "Черный")
    repr_str = repr(phone)
    assert "Smartphone" in repr_str
    assert "iPhone" in repr_str
    assert "15" in repr_str


def test_lawn_grass_repr():
    """Проверка repr травы."""
    grass = LawnGrass("Трава", "", 5000.0, 10,
                      "Германия", "14 дней", "Зеленый")
    repr_str = repr(grass)
    assert "LawnGrass" in repr_str
    assert "Германия" in repr_str
    assert "14 дней" in repr_str


def test_category_repr():
    """Проверка repr категории."""
    Category.category_count = 0
    Category.product_count = 0

    category = Category("Test", "Desc", [])
    repr_str = repr(category)
    assert "Category" in repr_str
    assert "Test" in repr_str


def test_product_str_with_zero_quantity():
    """Проверка строкового представления с нулевым количеством."""
    product = Product("Товар", "Описание", 100.0, 0)
    expected = "Товар, 100.0 руб. Остаток: 0 шт."
    assert str(product) == expected
