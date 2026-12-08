import argparse
import json
import re
from pathlib import Path

from lab_python_fp.cm_timer import cm_timer_1
from lab_python_fp.field import field
from lab_python_fp.gen_random import gen_random
from lab_python_fp.print_result import print_result
from lab_python_fp.unique import Unique


@print_result
def f1(data):
    return sorted(Unique(field(data, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(professions):
    return list(filter(lambda name: re.match(r"программист\b", name, re.IGNORECASE), professions))


@print_result
def f3(professions):
    return list(map(lambda name: f"{name} с опытом Python", professions))


@print_result
def f4(professions):
    salaries = gen_random(len(professions), 100_000, 200_000)
    return [f"{name}, зарплата {salary}\u00a0руб." for name, salary in zip(professions, salaries)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Обработка списка вакансий")
    parser.add_argument("path", type=Path, help="Путь к JSON-файлу с вакансиями")
    args = parser.parse_args()
    with args.path.open(encoding="utf-8-sig") as file:
        data = json.load(file)
    with cm_timer_1():
        f4(f3(f2(f1(data))))
