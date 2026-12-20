def field(items, *args):
    """
    Генератор field последовательно выдает значения ключей словаря.
    Если передан один аргумент - выдаются только значения полей.
    Если передано несколько аргументов - выдаются словари с данными полями.
    Элементы со значением None пропускаются.
    """
    assert len(args) > 0
    if len(args) == 1:
        key = args[0]
        for item in items:
            val = item.get(key)
            if val is not None:
                yield val
    else:
        for item in items:
            result = {key: item[key] for key in args if key in item and item[key] is not None}
            if result:
                yield result


if __name__ == '__main__':
    goods = [
        {'title': 'Ковер', 'price': 2000, 'color': 'green'},
        {'title': 'Диван для отдыха', 'color': 'black'}
    ]

    print("field(goods, 'title'):")
    for val in field(goods, 'title'):
        print(val)

    print("\nfield(goods, 'title', 'price'):")
    for val in field(goods, 'title', 'price'):
        print(val)
