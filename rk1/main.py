# Рубежный контроль №1
# Вариант запросов: А, предметная область №25: Раздел - Документ

# используется для сортировки
from operator import itemgetter


class Section:
    """Раздел"""
    def __init__(self, id, title, pages, doc_id):
        self.id = id
        self.title = title
        # количество страниц в разделе (количественный признак)
        self.pages = pages
        # для реализации связи один-ко-многим
        self.doc_id = doc_id


class Document:
    """Документ"""
    def __init__(self, id, name):
        self.id = id
        self.name = name


class SectionDocument:
    """
    'Разделы документа' для реализации
    связи многие-ко-многим
    """
    def __init__(self, doc_id, section_id):
        self.doc_id = doc_id
        self.section_id = section_id


# Документы
documents = [
    Document(1, 'Технический документ'),
    Document(2, 'Отчет о практике'),
    Document(3, 'Нормативный документ'),
    Document(4, 'Руководство пользователя'),
]

# Разделы
sections = [
    Section(1, 'Введение', 3, 1),
    Section(2, 'Архитектура системы', 12, 1),
    Section(3, 'Описание предприятия', 5, 2),
    Section(4, 'Индивидуальное задание', 9, 2),
    Section(5, 'Общие положения', 4, 3),
    Section(6, 'Установка', 7, 4),
    Section(7, 'Заключение', 2, 4),
]

sections_documents = [
    SectionDocument(1, 1),
    SectionDocument(1, 2),
    SectionDocument(2, 3),
    SectionDocument(2, 4),
    SectionDocument(3, 5),
    SectionDocument(4, 6),
    SectionDocument(4, 7),

    # раздел может входить в несколько документов
    SectionDocument(3, 1),
    SectionDocument(3, 7),
    SectionDocument(2, 1),
    SectionDocument(1, 6),
]


def main():
    """Основная функция"""

    # Соединение данных один-ко-многим
    one_to_many = [(s.title, s.pages, d.name)
                   for d in documents
                   for s in sections
                   if s.doc_id == d.id]

    # Соединение данных многие-ко-многим
    many_to_many_temp = [(d.name, sd.doc_id, sd.section_id)
                         for d in documents
                         for sd in sections_documents
                         if d.id == sd.doc_id]

    many_to_many = [(s.title, s.pages, doc_name)
                    for doc_name, doc_id, section_id in many_to_many_temp
                    for s in sections if s.id == section_id]

    print('Задание А1')
    # Все связанные разделы и документы, сортировка по документам
    res_11 = sorted(one_to_many, key=itemgetter(2))
    for title, pages, doc_name in res_11:
        print(f'{doc_name}: {title} ({pages} стр.)')

    print('\nЗадание А2')
    # Документы с суммарным количеством страниц разделов
    res_12_unsorted = []
    for d in documents:
        # Список разделов документа
        d_sections = list(filter(lambda i: i[2] == d.name, one_to_many))
        # Если в документе есть разделы
        if len(d_sections) > 0:
            d_pages_sum = sum(pages for _, pages, _ in d_sections)
            res_12_unsorted.append((d.name, d_pages_sum))

    # Сортировка по суммарному количеству страниц
    res_12 = sorted(res_12_unsorted, key=itemgetter(1), reverse=True)
    for doc_name, pages_sum in res_12:
        print(f'{doc_name}: {pages_sum} стр.')

    print('\nЗадание А3')
    # Документы, в названии которых есть слово «документ», и их разделы
    res_13 = {d.name: [title for title, _, doc_name in many_to_many
                       if doc_name == d.name]
              for d in documents
              if 'документ' in d.name.lower()}
    for doc_name, titles in res_13.items():
        print(f'{doc_name}: {", ".join(titles)}')


if __name__ == '__main__':
    main()
