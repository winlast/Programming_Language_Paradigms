# Лабораторная работа №2

## «Объектно-ориентированные возможности языка Python»

Выполнил: Синявский Станислав, группа ИУ5-31Б, вариант 25.

Преподаватели - Гапанюк Ю.Е., Нардид А.Н.

[← К списку работ](../README.md) · [Отчёт в PDF](report.pdf)

---

## Описание задания

Вариант N = 25.

1. Я создал виртуальное окружение и установил NumPy через pip.
2. Написано консольное приложение на Python 3 для работы с классами геометрических фигур.
3. Код фигур и тесты размещены в пакете lab_python_oop, а файл main.py находится в корне лабораторной работы.
4. Я вынес каждый класс в отдельный файл пакета lab_python_oop.
5. Создан абстрактный класс «Геометрическая фигура» с абстрактным методом вычисления площади.
6. Я создал класс «Цвет фигуры» со свойством для хранения цвета.
7. Я унаследовал класс «Прямоугольник» от класса «Геометрическая фигура». В конструктор передал ширину, высоту и цвет, сохранил цвет в отдельном объекте и переопределил метод вычисления площади.
8. Для класса «Круг» предусмотрен параметр радиуса. При вычислении площади использована константа math.pi.
9. Я унаследовал класс «Квадрат» от прямоугольника. В конструктор передал длину стороны. Для всех трёх фигур я реализовал __repr__ с методом format для вывода параметров, цвета и площади. Название каждой фигуры я задал полем класса и вернул его через метод класса.
10. В main.py созданы синий прямоугольник N × N, зелёный круг радиуса N и красный квадрат со стороной N. Параметры фигур выведены в консоль, суммарная площадь вычислена через numpy.sum.
11. Я проверил классы пятью модульными тестами.

[Исходное задание.](https://github.com/ugapanyuk/BKIT_2022/wiki/lab_python_oop)

## Текст программы

* [main.py](main.py)
* [lab_python_oop/figure.py](lab_python_oop/figure.py): абстрактный класс «Геометрическая фигура»
* [lab_python_oop/color.py](lab_python_oop/color.py): класс «Цвет фигуры»
* [lab_python_oop/rectangle.py](lab_python_oop/rectangle.py): класс «Прямоугольник»
* [lab_python_oop/circle.py](lab_python_oop/circle.py): класс «Круг»
* [lab_python_oop/square.py](lab_python_oop/square.py): класс «Квадрат»
* [lab_python_oop/test_figures.py](lab_python_oop/test_figures.py): модульный тест
* [requirements.txt](requirements.txt): внешний пакет, установленный через pip

## Экранные формы с примерами выполнения программы

```console
$ python3 -m venv .venv
$ source .venv/bin/activate
(.venv) $ pip install -r requirements.txt

(.venv) $ python main.py
Прямоугольник синего цвета шириной 25 и высотой 25 площадью 625.
Круг зеленого цвета радиусом 25 площадью 1963.50.
Квадрат красного цвета со стороной 25 площадью 625.
Суммарная площадь фигур (numpy.sum): 3213.50

(.venv) $ python -m unittest -v lab_python_oop.test_figures
test_circle (lab_python_oop.test_figures.TestFigures.test_circle) ... ok
test_color_property (lab_python_oop.test_figures.TestFigures.test_color_property) ... ok
test_figure_is_abstract (lab_python_oop.test_figures.TestFigures.test_figure_is_abstract) ... ok
test_rectangle (lab_python_oop.test_figures.TestFigures.test_rectangle) ... ok
test_square (lab_python_oop.test_figures.TestFigures.test_square) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```
