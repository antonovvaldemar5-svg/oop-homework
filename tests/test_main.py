import pytest
from src.main import Product, Category
import sys
from io import StringIO


class TestProduct:
    def test_product_init(self):
        """Проверка инициализации продукта"""
        product = Product("Test", "Description", 100.0, 10)
        assert product.name == "Test"
        assert product.description == "Description"
        assert product.price == 100.0
        assert product.quantity == 10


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
        Category.category_count = 0  # Сброс

        product = Product("Test", "Desc", 100.0, 5)
        category1 = Category("Cat1", "Desc", [product])
        assert Category.category_count == 1

        category2 = Category("Cat2", "Desc", [product])
        assert Category.category_count == 2

    def test_product_count(self):
        """Проверка подсчета товаров"""
        Category.category_count = 0
        Category.product_count = 0  # Сброс

        p1 = Product("P1", "Desc", 100.0, 5)
        p2 = Product("P2", "Desc", 200.0, 3)
        p3 = Product("P3", "Desc", 300.0, 7)

        category1 = Category("Cat1", "Desc", [p1, p2])
        assert Category.product_count == 2

        category2 = Category("Cat2", "Desc", [p3])
        assert Category.product_count == 3


class TestMainFunctionality:
    def test_product_creation_main(self):
        """Тестирование создания продуктов как в main"""
        product = Product("Samsung Galaxy S23 Ultra",
                          "256GB, Серый цвет, 200MP камера",
                          180000.0, 5)

        assert product.name == "Samsung Galaxy S23 Ultra"
        assert "256GB" in product.description
        assert product.price == 180000.0
        assert product.quantity == 5

    def test_category_creation_main(self):
        """Тестирование создания категорий как в main"""
        p1 = Product("Product1", "Desc1", 100.0, 5)
        p2 = Product("Product2", "Desc2", 200.0, 3)

        category = Category("Смартфоны",
                            "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
                            [p1, p2])

        assert category.name == "Смартфоны"
        assert "коммуникации" in category.description
        assert len(category.products) == 2

    def test_category_counters_main(self):
        """Тестирование счетчиков как в main"""
        # Сброс счетчиков
        Category.category_count = 0
        Category.product_count = 0

        # Первая категория с 3 товарами
        p1 = Product("P1", "Desc", 100.0, 5)
        p2 = Product("P2", "Desc", 200.0, 3)
        p3 = Product("P3", "Desc", 300.0, 7)

        category1 = Category("Cat1", "Desc", [p1, p2, p3])
        assert Category.category_count == 1
        assert Category.product_count == 3

        # Вторая категория с 1 товаром
        p4 = Product("P4", "Desc", 400.0, 2)
        category2 = Category("Cat2", "Desc", [p4])

        assert Category.category_count == 2
        assert Category.product_count == 4

    def test_escape_quotes_in_product_name(self):
        """Тестирование названия товара с кавычками"""
        product = Product('55" QLED 4K', "Фоновая подсветка", 123000.0, 7)
        assert '55"' in product.name
        assert product.price == 123000.0


def test_main_execution():
    """Тестирование выполнения кода в if __name__ == '__main__'"""
    # Импортируем и запускаем main.py
    import src.main

    # После импорта проверяем, что счетчики установились
    # (код в if __name__ == '__main__' не выполнится при импорте,
    # но мы проверим классы)
    assert hasattr(src.main, 'Product')
    assert hasattr(src.main, 'Category')


# Дополнительные тесты для полного покрытия
def test_all_product_attributes():
    """Проверка всех атрибутов продукта"""
    product = Product("Test", "Description", 99.99, 42)

    attributes = ['name', 'description', 'price', 'quantity']
    for attr in attributes:
        assert hasattr(product, attr), f"Product missing attribute: {attr}"

    assert isinstance(product.name, str)
    assert isinstance(product.description, str)
    assert isinstance(product.price, float)
    assert isinstance(product.quantity, int)


def test_all_category_attributes():
    """Проверка всех атрибутов категории"""
    category = Category("Test", "Description", [])

    attributes = ['name', 'description', 'products']
    for attr in attributes:
        assert hasattr(category, attr), f"Category missing attribute: {attr}"

    assert isinstance(category.name, str)
    assert isinstance(category.description, str)
    assert isinstance(category.products, list)


def test_class_attributes():
    """Проверка атрибутов класса Category"""
    assert hasattr(Category, 'category_count')
    assert hasattr(Category, 'product_count')
    assert isinstance(Category.category_count, int)
    assert isinstance(Category.product_count, int)


    def test_run_main_code():
        """Запускаем код из if __name__ == '__main__'"""
        import sys
        from io import StringIO

        # Сохраняем оригинальный stdout
        old_stdout = sys.stdout
        sys.stdout = StringIO()

        try:
            # Импортируем и выполняем код
            import src.main

            # Создаем объекты как в main
            from src.main import Product, Category

            product1 = Product("Samsung Galaxy S23 Ultra",
                               "256GB, Серый цвет, 200MP камера",
                               180000.0, 5)
            product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
            product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

            category1 = Category("Смартфоны",
                                 "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
                                 [product1, product2, product3])

            category2 = Category("Телевизоры",
                                 "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником",
                                 [Product('55" QLED 4K', "Фоновая подсветка", 123000.0, 7)])

            # Проверяем вывод (опционально)
            output = sys.stdout.getvalue()

        finally:
            # Восстанавливаем stdout
            sys.stdout = old_stdout

        # Проверяем, что объекты созданы
        assert product1.name == "Samsung Galaxy S23 Ultra"
        assert len(category1.products) == 3
        assert Category.category_count >= 2

        def test_main_execution():
            """Тестируем выполнение кода в if __name__ == '__main__'"""
            import sys
            from io import StringIO
            import subprocess
            import os

            # Полный путь к main.py
            main_path = os.path.join(os.path.dirname(__file__), '..', 'src', 'main.py')

            # Запускаем main.py как отдельный процесс
            result = subprocess.run([sys.executable, main_path],
                                    capture_output=True,
                                    text=True,
                                    cwd=os.path.dirname(__file__))

            # Проверяем, что выполнение успешно
            assert result.returncode == 0

            # Проверяем, что в выводе есть ожидаемые строки
            assert "Samsung Galaxy S23 Ultra" in result.stdout
            assert "Iphone 15" in result.stdout
            assert "Смартфоны" in result.stdout
            assert "Телевизоры" in result.stdout