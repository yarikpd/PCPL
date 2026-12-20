import os
import zipfile
import xml.sax.saxutils as saxutils

SRC_DOCX = 'lr1/ЛР1 Полосухин.docx'
DST_DOCX = 'lr3/ЛР3 Полосухин.docx'


def make_p_header(bold_prefix, text):
    return (
        '<w:p><w:pPr><w:pStyle w:val="afa"/><w:spacing w:line="360" w:lineRule="auto"/>'
        '<w:ind w:left="284"/></w:pPr><w:r><w:rPr><w:b/><w:sz w:val="28"/><w:szCs w:val="28"/>'
        f'</w:rPr><w:t xml:space="preserve">{saxutils.escape(bold_prefix)}</w:t></w:r>'
        f'<w:r><w:t>{saxutils.escape(text)}</w:t></w:r></w:p>'
    )


def make_p_text(text):
    return (
        f'<w:p><w:pPr><w:pStyle w:val="afd"/></w:pPr><w:r><w:t>{saxutils.escape(text)}</w:t></w:r></w:p>'
    )


def make_p_section_title(title):
    return (
        '<w:p><w:pPr><w:pStyle w:val="afc"/><w:rPr><w:lang w:val="ru-RU"/></w:rPr></w:pPr>'
        f'<w:r><w:rPr><w:lang w:val="ru-RU"/></w:rPr><w:t>{saxutils.escape(title)}</w:t></w:r></w:p>'
    )


def make_p_file_title(title):
    return (
        f'<w:p><w:pPr><w:pStyle w:val="afe"/></w:pPr><w:r><w:t>{saxutils.escape(title)}</w:t></w:r></w:p>'
    )


def make_p_code_line(line):
    if not line.strip():
        return '<w:p><w:pPr><w:pStyle w:val="afb"/></w:pPr></w:p>'
    line_clean = line.replace('\t', '    ')
    return (
        '<w:p><w:pPr><w:pStyle w:val="afb"/></w:pPr><w:r>'
        f'<w:t xml:space="preserve">{saxutils.escape(line_clean)}</w:t></w:r></w:p>'
    )


def make_p_empty():
    return '<w:p/>'


def make_p_conclusion(bold_prefix, text):
    return (
        '<w:p><w:pPr><w:spacing w:line="360" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:b/>'
        f'<w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr><w:t xml:space="preserve">{saxutils.escape(bold_prefix)}</w:t></w:r>'
        f'<w:r><w:rPr><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>{saxutils.escape(text)}</w:t></w:r></w:p>'
    )


def generate_doc():
    with zipfile.ZipFile(SRC_DOCX, 'r') as z_in:
        file_map = {name: z_in.read(name) for name in z_in.namelist()}

    xml = file_map['word/document.xml'].decode('utf-8')

    # 1. Update Title Page
    br_marker = '<w:br w:type="page"/>'
    br_idx = xml.find(br_marker)
    p_end = xml.find('</w:p>', br_idx) + len('</w:p>')

    title_part = xml[:p_end]
    title_part = title_part.replace('Лабораторная работа №1', 'Лабораторная работа №3')
    title_part = title_part.replace('Основные конструкции языка Python', 'Функциональные возможности языка Python')

    # 2. Extract sectPr
    sect_idx = xml.rfind('<w:sectPr')
    sect_part = xml[sect_idx:]

    # 3. Build new body content
    body_parts = []

    # Цель работы и Задание
    body_parts.append(make_p_header('Цель работы: ', 'изучение возможностей функционального программирования в языке Python.'))
    body_parts.append(make_p_header('Задание: ', 'разработать комплекс программ на языке Python 3 с использованием функционального подхода.'))
    body_parts.append(make_p_empty())

    # Описание работы
    body_parts.append(make_p_text('Программа разработана в виде консольного приложения на языке Python 3 с использованием функциональной парадигмы программирования. Все файлы проекта, содержащие решения отдельных задач, располагаются в пакете lab_python_fp, при этом решение каждой задачи размещено в отдельном модуле.'))
    body_parts.append(make_p_text('В рамках лабораторной работы выполнены следующие задачи:'))
    body_parts.append(make_p_text('1) Реализация генератора field (модуль field.py), который последовательно выдает значения ключей словаря: при одном аргументе выдаются только значения полей, при нескольких аргументах — словари с данными полями (значения None и полностью пустые записи пропускаются);'))
    body_parts.append(make_p_text('2) Реализация генератора случайных чисел gen_random (модуль gen_random.py), последовательно выдающего заданное количество псевдослучайных целых чисел в заданном диапазоне от минимума до максимума включительно;'))
    body_parts.append(make_p_text('3) Реализация класса-итератора Unique (модуль unique.py), фильтрующего дубликаты из списков и генераторов без модификации возвращаемых данных, с поддержкой именованного параметра ignore_case для игнорирования регистра строк через конструкцию **kwargs;'))
    body_parts.append(make_p_text('4) Реализация сортировки числового массива по модулю в порядке убывания (модуль sort.py) двумя способами: с использованием lambda-функции и без использования lambda-функции с помощью стандартной функции sorted;'))
    body_parts.append(make_p_text('5) Реализация декоратора print_result (модуль print_result.py), выводящего имя функции и результат её выполнения (для списков — элементы в столбик, для словарей — пары «ключ = значение» в столбик, для прочих типов — строковое представление) и возвращающего исходный результат;'))
    body_parts.append(make_p_text('6) Реализация контекстных менеджеров замера времени выполнения блока кода cm_timer_1 (на основе класса) и cm_timer_2 (с использованием библиотеки contextlib) в модуле cm_timer.py;'))
    body_parts.append(make_p_text('7) Комплексная обработка реального фрагмента списка вакансий data_light.json (модуль process_data.py) с реализацией функций f1 (получение уникальных профессий без учета регистра), f2 (фильтрация профессий программистов через filter), f3 (добавление фразы «с опытом Python» через map), f4 (генерация зарплат от 100 000 до 200 000 руб. и объединение в пары через zip) и замером общего времени работы с помощью контекстного менеджера cm_timer_1;'))
    body_parts.append(make_p_text('8) Разработка набора модульных тестов на основе библиотеки unittest (модуль test_lab.py) для всесторонней автоматизированной проверки всех разработанных функций, генераторов, классов-итераторов и контекстных менеджеров.'))
    body_parts.append(make_p_empty())

    # Листинг программы
    body_parts.append(make_p_section_title('Листинг программы'))

    source_files = [
        ('Файл lab_python_fp/field.py', 'lr3/lab_python_fp/field.py'),
        ('Файл lab_python_fp/gen_random.py', 'lr3/lab_python_fp/gen_random.py'),
        ('Файл lab_python_fp/unique.py', 'lr3/lab_python_fp/unique.py'),
        ('Файл lab_python_fp/sort.py', 'lr3/lab_python_fp/sort.py'),
        ('Файл lab_python_fp/print_result.py', 'lr3/lab_python_fp/print_result.py'),
        ('Файл lab_python_fp/cm_timer.py', 'lr3/lab_python_fp/cm_timer.py'),
        ('Файл lab_python_fp/process_data.py', 'lr3/lab_python_fp/process_data.py'),
        ('Файл lab_python_fp/__init__.py', 'lr3/lab_python_fp/__init__.py'),
        ('Файл main.py', 'lr3/main.py'),
        ('Файл test_lab.py (модульные тесты)', 'lr3/test_lab.py'),
    ]

    for title, path in source_files:
        body_parts.append(make_p_file_title(title))
        with open(path, 'r', encoding='utf-8') as f:
            lines = f.read().splitlines()
        for line in lines:
            body_parts.append(make_p_code_line(line))
        body_parts.append(make_p_empty())

    # Результаты работы программы
    body_parts.append(make_p_section_title('Результаты работы программы'))

    results = [
        (
            '1. Результат работы генератора полей словаря field.py:',
            [
                '$ python lab_python_fp/field.py',
                "field(goods, 'title'):",
                'Ковер',
                'Диван для отдыха',
                '',
                "field(goods, 'title', 'price'):",
                "{'title': 'Ковер', 'price': 2000}",
                "{'title': 'Диван для отдыха'}"
            ]
        ),
        (
            '2. Результат работы генератора случайных чисел gen_random.py:',
            [
                '$ python lab_python_fp/gen_random.py',
                'gen_random(5, 1, 3):',
                '2, 1, 2, 2, 3'
            ]
        ),
        (
            '3. Результат работы класса-итератора уникальных элементов unique.py:',
            [
                '$ python lab_python_fp/unique.py',
                '--- Тест 1: список с повторяющимися числами ---',
                '[1, 2]',
                '',
                '--- Тест 2: генератор случайных чисел ---',
                '[2, 1, 3]',
                '',
                '--- Тест 3: строки с ignore_case=False ---',
                "['a', 'A', 'b', 'B']",
                '',
                '--- Тест 4: строки с ignore_case=True ---',
                "['a', 'b']"
            ]
        ),
        (
            '4. Результат работы программы сортировки по модулю sort.py:',
            [
                '$ python lab_python_fp/sort.py',
                '[123, 100, -100, -30, 4, -4, 1, -1, 0]',
                '[123, 100, -100, -30, 4, -4, 1, -1, 0]'
            ]
        ),
        (
            '5. Результат работы декоратора вывода результатов print_result.py:',
            [
                '$ python lab_python_fp/print_result.py',
                '!!!!!!!!',
                'test_1',
                '1',
                'test_2',
                'iu5',
                'test_3',
                'a = 1',
                'b = 2',
                'test_4',
                '1',
                '2'
            ]
        ),
        (
            '6. Результат работы контекстных менеджеров времени cm_timer.py:',
            [
                '$ python lab_python_fp/cm_timer.py',
                '--- Тестирование cm_timer_1 (класс) ---',
                'time: 1.5050327777862549',
                '',
                '--- Тестирование cm_timer_2 (contextlib) ---',
                'time: 1.5044517517089844'
            ]
        ),
        (
            '7. Результат работы комплексного сценария обработки вакансий process_data.py:',
            [
                '$ python lab_python_fp/process_data.py data_light.json',
                'f1',
                '... [всего выведено 2266 уникальных профессий без учета регистра] ...',
                'Штукатур-маляр',
                'эколог',
                'Экономист',
                'Юрисконсульт',
                'Юрист',
                'f2',
                'Программист',
                'Программист / Senior Developer',
                'Программист 1С',
                'Программист C#',
                'Программист С++',
                'Программист С++/С#/Java',
                'Программист/ Junior Developer',
                'Программист/ технический специалист',
                'Программистр-разработчик  информационных систем',
                'f3',
                'Программист с опытом Python',
                'Программист / Senior Developer с опытом Python',
                'Программист 1С с опытом Python',
                'Программист C# с опытом Python',
                'Программист С++ с опытом Python',
                'Программист С++/С#/Java с опытом Python',
                'Программист/ Junior Developer с опытом Python',
                'Программист/ технический специалист с опытом Python',
                'Программистр-разработчик  информационных систем с опытом Python',
                'f4',
                'Программист с опытом Python, зарплата 176653 руб.',
                'Программист / Senior Developer с опытом Python, зарплата 195715 руб.',
                'Программист 1С с опытом Python, зарплата 110973 руб.',
                'Программист C# с опытом Python, зарплата 165115 руб.',
                'Программист С++ с опытом Python, зарплата 197946 руб.',
                'Программист С++/С#/Java с опытом Python, зарплата 131173 руб.',
                'Программист/ Junior Developer с опытом Python, зарплата 111250 руб.',
                'Программист/ технический специалист с опытом Python, зарплата 156731 руб.',
                'Программистр-разработчик  информационных систем с опытом Python, зарплата 109385 руб.',
                'time: 0.07875823974609375'
            ]
        ),
        (
            '8. Результат запуска модульных тестов test_lab.py:',
            [
                '$ python -m unittest -v test_lab.py',
                'test_cm_timers (test_lab.TestLabPythonFP) ... ok',
                'test_field_multiple_args (test_lab.TestLabPythonFP) ... ok',
                'test_field_single_arg (test_lab.TestLabPythonFP) ... ok',
                'test_gen_random (test_lab.TestLabPythonFP) ... ok',
                'test_print_result_decorator (test_lab.TestLabPythonFP) ... ok',
                'test_process_data_pipeline (test_lab.TestLabPythonFP) ... ok',
                'test_sort (test_lab.TestLabPythonFP) ... ok',
                'test_unique_generator (test_lab.TestLabPythonFP) ... ok',
                'test_unique_ignore_case_false (test_lab.TestLabPythonFP) ... ok',
                'test_unique_ignore_case_true (test_lab.TestLabPythonFP) ... ok',
                'test_unique_numbers (test_lab.TestLabPythonFP) ... ok',
                '',
                '----------------------------------------------------------------------',
                'Ran 11 tests in 0.001s',
                '',
                'OK'
            ]
        )
    ]

    for title, lines in results:
        body_parts.append(make_p_file_title(title))
        for line in lines:
            body_parts.append(make_p_code_line(line))
        body_parts.append(make_p_empty())

    # Вывод
    conclusion_text = (
        'В ходе выполнения лабораторной работы были изучены ключевые возможности функционального '
        'программирования в языке Python 3. Были разработаны и протестированы генераторы field и gen_random '
        'с использованием ключевого слова yield, обеспечивающие эффективную ленивую генерацию последовательностей '
        'без избыточного расходования оперативной памяти. Был реализован класс-итератор Unique с методами __iter__ '
        'и __next__, корректно фильтрующий дубликаты как из списков, так и из генераторов, а также поддерживающий '
        'нечувствительность к регистру строк через **kwargs. Было исследовано применение анонимных lambda-функций '
        'и встроенной функции sorted для сортировки последовательностей по заданному критерию. Разработан декоратор '
        '@print_result с сохранением метаданных декорируемых функций с помощью functools.wraps и контекстные менеджеры '
        'замера времени выполнения cm_timer_1 (на основе классов и протокола менеджеров контекста __enter__/__exit__) '
        'и cm_timer_2 (с использованием библиотеки contextlib и генератора). На практике была решена задача комплексной '
        'потоковой обработки реального набора данных вакансий data_light.json с композицией функций высшего порядка map и '
        'filter, генератора случайных чисел и встроенной функции zip. Разработанный набор модульных тестов в модуле '
        'test_lab.py подтвердил корректность работы всех реализованных компонентов функционального программирования.'
    )
    body_parts.append(make_p_conclusion('Вывод: ', conclusion_text))

    # Сборка финального document.xml
    full_document_xml = title_part + ''.join(body_parts) + sect_part
    file_map['word/document.xml'] = full_document_xml.encode('utf-8')

    # Запись в результирующий docx
    with zipfile.ZipFile(DST_DOCX, 'w', compression=zipfile.ZIP_DEFLATED) as z_out:
        for name, data in file_map.items():
            z_out.writestr(name, data)

    print(f'Отчет успешно создан: {DST_DOCX} (размер: {os.path.getsize(DST_DOCX)} байт)')


if __name__ == '__main__':
    generate_doc()
