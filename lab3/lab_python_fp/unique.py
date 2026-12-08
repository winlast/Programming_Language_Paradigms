from lab_python_fp.gen_random import gen_random


class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get("ignore_case", False)
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            key = item
            if self.ignore_case and isinstance(item, str):
                key = item.casefold()
            if key not in self.seen:
                self.seen.add(key)
                return item
        raise StopIteration


if __name__ == "__main__":
    print(list(Unique([1, 1, 2, 2, 1])))
    print(list(Unique(gen_random(10, 1, 3))))
    letters = ["a", "A", "b", "B", "a", "A", "b", "B"]
    print(list(Unique(letters)))
    print(list(Unique(letters, ignore_case=True)))
