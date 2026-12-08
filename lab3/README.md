<div align="center">

**Московский государственный технический университет им. Н.Э. Баумана**

Кафедра ИУ5 «Системы обработки информации и управления»

Курс «Парадигмы и конструкции языков программирования»

# Отчёт по лабораторной работе №3
## «Функциональные возможности языка Python»

</div>

| | |
|---|---|
| **Выполнил** | Синявский Станислав, группа ИУ5-31Б |
| **Преподаватели** | Гапанюк Ю.Е., Нардид А.Н. |
| **Год** | 2026 |

[← К списку работ](../README.md) · [PDF](report.pdf) · [DOCX](report.docx) · [Задание](https://github.com/ugapanyuk/BKIT_2022/wiki/lab_python_fp)

## Описание задания и запуск

Решены семь задач из методички. Каждый модуль можно запустить из `lab3` отдельно.

| Модуль | Задание |
|---|---|
| [field](lab_python_fp/field.py) | Генератор полей словарей |
| [gen_random](lab_python_fp/gen_random.py) | Генератор случайных чисел |
| [unique](lab_python_fp/unique.py) | Итератор без повторов |
| [sort](lab_python_fp/sort.py) | Два способа сортировки по модулю |
| [print_result](lab_python_fp/print_result.py) | Декоратор печати результата |
| [cm_timer](lab_python_fp/cm_timer.py) | Два контекстных менеджера для замера времени |
| [process_data](lab_python_fp/process_data.py) | Цепочка обработки вакансий |

```bash
cd lab3
for task in field gen_random unique sort print_result cm_timer; do
    python3 -m lab_python_fp.$task
done
python3 -m lab_python_fp.process_data data_demo.json
```

`data_demo.json` содержит названия нескольких вакансий из [файла методички](https://github.com/ugapanyuk/BKIT_2021/blob/main/notebooks/fp/files/data_light.json). Для проверки на всём наборе используйте `python3 -m lab_python_fp.process_data data_light.json`. Я скачал полный файл по ссылке из методички в локальную папку lab3 и проверил на нём программу.
