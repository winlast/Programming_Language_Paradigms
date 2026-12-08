def select_fields(item, keys):
    """Создаёт словарь только из присутствующих полей."""
    return {key: item[key] for key in keys if item.get(key) is not None}


def field(items, *args):
    """Выбирает указанные поля из каждого словаря."""
    assert args, "Укажите хотя бы одно поле"
    for item in items:
        selected = select_fields(item, args)
        if selected:
            yield selected[args[0]] if len(args) == 1 else selected


if __name__ == "__main__":
    goods = [
        {"title": "Ковер", "price": 2000, "color": "green"},
        {"title": "Диван для отдыха", "color": "black"},
        {"price": None},
    ]
    print(list(field(goods, "title")))
    print(list(field(goods, "title", "price")))
