
class Product:
    def __init__(self,name:str,price:int|float,stock:int):
        """Инициализация товара
                   name (str): Название товара
                   price (float): Цена товара
                   stock (int): Количество товара на складе
               """
        if not isinstance(name,str):
            raise ValueError('Некорретный ввод имени товара')
        if not isinstance(price,int|float):
            raise ValueError('Некорретный ввод цены товара')
        if not isinstance(stock, int):
            raise ValueError('Некорретный ввод количества товара')

        self.name = name
        self.price = price
        self.stock = stock

    def update_stock(self,quantity):
        """Проверяем корректность ввода количества товара, проверяем достаточность товара на складе"""
        if not isinstance(quantity,int):
            raise ValueError('Некорретный ввод количества приобретаемого товара')

        self.stock -= quantity
        if self.stock  < 0:
            raise ValueError(f"Ошибка: Недостаточно товара на складе. Доступно: {self.stock + quantity}, запрошено: {quantity}")
        else:
            return self.stock

    def __str__(self):
        """Красивое строковое представление товара"""
        return f"{self.name} - Цена: {self.price} руб., В наличии: {self.stock} шт."

    def __repr__(self):
        """Представление для отладки"""
        return f"Product('{self.name}', {self.price}, {self.stock})"

class Order:
    def __init__(self):
        """"Словарь для набора товвара в корзину"""
        self.products = {}

    def add_product(self,product,quantity):
        """Проверка корректности ввода количества товара и добавление товара в корзину товаров"""
        if not isinstance(quantity,int):
            raise ValueError('Некорретный ввод количества приобретаемого товара')
        if product.stock < 0:
            raise ValueError('Товара недостаточно на складе')
        else:
            if product in self.products:
                self.products[product] += quantity

            else:
                self.products[product] = quantity
        product.update_stock(quantity)

    def return_product(self,product,quantity):
        """Проверка корректности ввода количества товара и удаление товара из корзины товаров"""
        if not isinstance(quantity,int):
            raise ValueError('Некорретный ввод количества приобретаемого товара')

        # if product in self.products:
        self.products[product] -= quantity

        product.update_stock(-quantity)

        if self.products[product] == 0:
            del self.products[product]


    def list_order(self):
        """"Выводим содержание корзины для отладки и проверки доп.задания (удалить товар из корзины если его количество 0)"""

        print("Товары в корзине:")
        for i,j in self.products.items():
            print(f'Товар: {i.name} - Количество: {j} шт.')

    def calculate_total(self):
        total_sum = 0
        for i,j in self.products.items():
            total_sum += i.price * j
        return total_sum


class Store:
    def __init__(self):
        self.products = []
    def add_product(self,product):
        """Добавляем товар в список товаров магазина"""
        self.products.append(product)

    def list_products(self):

        """"Выводим список доступных товаров в магазине"""
        if not self.products:
            print("В магазине нет товаров")
            return

        print("Товары в магазине:")
        for i, product in enumerate(self.products, 1):
            print(f"{i}. {product}")


    def create_order(self):
        """Создаем заказ"""
        return Order()


#Test
store = Store()

    # Создаем товары
product1 = Product("Ноутбук", 1000, 5)
product2 = Product("Смартфон", 500, 10)

    # Добавляем товары в магазин
store.add_product(product1)
store.add_product(product2)

    # Список всех товаров
store.list_products()

    # Создаем заказ
order = store.create_order()

    # Добавляем товары в заказ
order.add_product(product1, 2)
order.add_product(product2, 3)

print()

order.list_order()
    # Выводим общую стоимость заказа
total = order.calculate_total()
print(f"Общая стоимость заказа: {total}")

print()
    # Проверяем остатки на складе после заказа
store.list_products()
print()

order.return_product(product1, 2)
order.return_product(product2, 3)


store.list_products()
print()
order.list_order()

