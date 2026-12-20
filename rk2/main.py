# используется для сортировки
from operator import itemgetter


class Browser:
    def __init__(self, id, name, ram, comp_id):
        self.id = id
        self.name = name
        self.ram = ram
        self.comp_id = comp_id


class Computer:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class BrowserComputer:
    def __init__(self, comp_id, browser_id):
        self.comp_id = comp_id
        self.browser_id = browser_id


# Компьютеры
computers = [
    Computer(1, 'Рабочая станция Alpha'),
    Computer(2, 'Офисный ПК Dell'),
    Computer(3, 'Сервер разработки'),
    Computer(4, 'Ноутбук ThinkPad'),
    Computer(5, 'Тестовый стенд QA'),
]

# Браузеры
browsers = [
    Browser(1, 'Амиго', 512, 1),
    Browser(2, 'Атом', 768, 2),
    Browser(3, 'Аврора', 640, 1),
    Browser(4, 'Яндекс.Браузер', 1536, 3),
    Browser(5, 'Google Chrome', 2048, 2),
    Browser(6, 'Mozilla Firefox', 1280, 4),
    Browser(7, 'Архимед', 450, 3),
    Browser(8, 'Safari', 896, 5),
]

# Связь многие-ко-многим
browsers_computers = [
    BrowserComputer(1, 1),
    BrowserComputer(1, 3),
    BrowserComputer(1, 7),
    BrowserComputer(2, 1),
    BrowserComputer(2, 2),
    BrowserComputer(2, 5),
    BrowserComputer(3, 3),
    BrowserComputer(3, 4),
    BrowserComputer(3, 7),
    BrowserComputer(4, 2),
    BrowserComputer(4, 5),
    BrowserComputer(4, 6),
    BrowserComputer(5, 4),
    BrowserComputer(5, 6),
    BrowserComputer(5, 8),
]


def query_v1(computers, browsers):
    return [
        (b.name, c.name)
        for c in computers
        for b in browsers
        if b.comp_id == c.id and b.name.startswith('А')
    ]


def query_v2(computers, browsers):
    result = []
    for c in computers:
        c_rams = [b.ram for b in browsers if b.comp_id == c.id]
        if c_rams:
            result.append((c.name, min(c_rams)))
    return sorted(result, key=itemgetter(1))


def query_v3(computers, browsers, browsers_computers):
    many_to_many_temp = [
        (c.name, bc.browser_id)
        for c in computers
        for bc in browsers_computers
        if c.id == bc.comp_id
    ]
    many_to_many = [
        (b.name, comp_name)
        for comp_name, browser_id in many_to_many_temp
        for b in browsers
        if b.id == browser_id
    ]
    return sorted(many_to_many, key=itemgetter(0))


def main():
    print('Задание В1')
    print(query_v1(computers, browsers))

    print('\nЗадание В2')
    print(query_v2(computers, browsers))

    print('\nЗадание В3')
    print(query_v3(computers, browsers, browsers_computers))


if __name__ == '__main__':
    main()
