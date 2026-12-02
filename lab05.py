from typing import TypedDict


class Product(TypedDict):
    name: str
    category: str
    quantity: int


# 01. Подготовительный эксперимент: аргументы и объекты
def modify_list(FunList: list[int]) -> None:
    print(f"До изменения: FunList = {FunList}, id = {id(FunList)}")
    FunList.append(89)
    print(f"После Изменения: FunList = {FunList}, id = {id(FunList)}")


def reassign_str(FunStr: str) -> None:
    print(f"До присваивания: FunStr = '{FunStr}', id = {id(FunStr)}")
    FunStr = FunStr + "_seven"
    print(f"После присваивания: FunStr = '{FunStr}', id = {id(FunStr)}")


def reassign_int(FunNum: int) -> None:
    print(f"До присваивания: FunNum = {FunNum}, id = {id(FunNum)}")
    FunNum = FunNum + 100
    print(f"После присваивания: FunNum = {FunNum}, id = {id(FunNum)}")


# 02. Практикум по вариантам: разные способы передачи аргументов
def package_weight(weight, /, count=1, *, packaging=0):
    return weight * count + packaging


def total_letters(*names):
    return sum(len(name) for name in names)


def stock_card(code, **fields):
    card = {"code": code}
    card.update(fields)
    return card


assert package_weight(2) == 2
assert package_weight(2, 3) == 6
assert package_weight(2, count=3, packaging=1) == 7

assert total_letters() == 0
assert total_letters("Кот") == 3
assert total_letters("Кот", "Дом", "") == 6

assert stock_card("A1") == {"code": "A1"}
assert stock_card("A1", quantity=5) == {"code": "A1", "quantity": 5}
assert stock_card("B2", quantity=10, shelf="R3") == {
    "code": "B2",
    "quantity": 10,
    "shelf": "R3",
}

assert package_weight(5, 4) == 20
assert package_weight(5, count=4, packaging=2) == 22
assert total_letters("Склад №1", "Коробка") == 15
assert stock_card("C3", quantity=15, shelf="R1", fragile=True) == {
    "code": "C3",
    "quantity": 15,
    "shelf": "R1",
    "fragile": True,
}

# Наблюдение ошибочных вызовов:
# package_weight(weight=2)   # TypeError: positional-only argument
# package_weight(2, 3, 1)    # TypeError: takes 1 to 2 positional arguments


# 04. Что должна делать ваша функция
def move_products(
    source: list[Product],
    destination: list[Product],
    categories: set[str],
    min_quantity: int,
) -> list[Product]:
    kept: list[Product] = []
    for item in source:
        if item["category"] in categories and item["quantity"] > min_quantity:
            destination.append(item)
        else:
            kept.append(item)
    source[:] = kept
    return destination


# 05. Тестирование
def test_move_single_product() -> None:
    a: Product = {"name": "Мышь", "category": "Периферия", "quantity": 4}
    b: Product = {"name": "Клавиатура", "category": "Периферия", "quantity": 12}
    c: Product = {"name": "Монитор", "category": "Экраны", "quantity": 8}
    source: list[Product] = [a, b]
    destination: list[Product] = [c]

    result = move_products(source, destination, {"Периферия"}, 10)

    assert source == [a]
    assert destination == [c, b]
    assert result is destination


def test_move_multiple_consecutive() -> None:
    p1: Product = {"name": "Кабель HDMI", "category": "Кабели", "quantity": 25}
    p2: Product = {"name": "Кабель USB-C", "category": "Кабели", "quantity": 15}
    p3: Product = {"name": "Ноутбук", "category": "Ноутбуки", "quantity": 20}
    source: list[Product] = [p1, p2, p3]
    destination: list[Product] = []

    result = move_products(source, destination, {"Кабели"}, 10)

    assert source == [p3]
    assert destination == [p1, p2]
    assert result is destination


def test_move_none_matching() -> None:
    p1: Product = {"name": "Мышь", "category": "Периферия", "quantity": 3}
    p2: Product = {"name": "Монитор", "category": "Экраны", "quantity": 50}
    p3: Product = {"name": "Принтер", "category": "Оргтехника", "quantity": 5}
    source: list[Product] = [p1, p2]
    destination: list[Product] = [p3]

    result = move_products(source, destination, {"Периферия"}, 10)

    assert source == [p1, p2]
    assert destination == [p3]
    assert result is destination


def test_move_empty_source() -> None:
    """Тест 4: первый список пуст, ошибка не возникает."""
    p1: Product = {"name": "Сканер", "category": "Оргтехника", "quantity": 7}
    source: list[Product] = []
    destination: list[Product] = [p1]

    result = move_products(source, destination, {"Периферия"}, 5)

    assert source == []
    assert destination == [p1]
    assert result is destination


def test_move_preserves_existing_destination() -> None:
    d1: Product = {"name": "Веб-камера", "category": "Периферия", "quantity": 14}
    d2: Product = {"name": "Гарнитура", "category": "Периферия", "quantity": 11}
    s1: Product = {"name": "Микрофон", "category": "Периферия", "quantity": 18}
    source: list[Product] = [s1]
    destination: list[Product] = [d1, d2]

    result = move_products(source, destination, {"Периферия"}, 10)

    assert source == []
    assert destination == [d1, d2, s1]
    assert result is destination


def test_move_quantity_equal_threshold() -> None:
    p1: Product = {"name": "Клавиатура", "category": "Периферия", "quantity": 10}
    p2: Product = {"name": "Коврик", "category": "Периферия", "quantity": 11}
    source: list[Product] = [p1, p2]
    destination: list[Product] = []

    result = move_products(source, destination, {"Периферия"}, 10)

    assert source == [p1]
    assert destination == [p2]
    assert result is destination


print("Список")
List = [42, 52, 67]
print(f"До вызова: List = {List}, id = {id(List)}")
modify_list(List)
print(f"После вызов: List = {List}, id = {id(List)}\n")

print("Строка")
Str = "six"
print(f"До вызова: Str = '{Str}', id = {id(Str)}")
reassign_str(Str)
print(f"После вызова: Str = '{Str}', id = {id(Str)}\n")

print("Число")
Num = 1410
print(f"До вызова: FunNum = {Num}, id = {id(Num)}")
reassign_int(Num)
print(f"После вызова: FunNum = {Num}, id = {id(Num)}")

test_move_single_product()
test_move_multiple_consecutive()
test_move_none_matching()
test_move_empty_source()
test_move_preserves_existing_destination()
test_move_quantity_equal_threshold()
