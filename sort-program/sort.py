# 1. Name:
#    Jared
# 2. Assignment Name:
#    Lab 08: Sort
# 3. Assignment Description:
#    This code reads data from the json file, then there is
#    a function we use that uses an algorithm to sort all the data
#    into a list alphabetically, then we display that data. There
#    are also asserts that catch if anything in the program breaks
#    so we don't break anything we don't want to break.
# 4. What was the hardest part?
#    Fully understanding how the sort function should behave.
#    The other thing was definetly figuring out where the asserts
#    should exist in the code, and understand what kind of assert
#    should be used.
# 5. How long did it take?
#    It took me about 4 hours to complete this assignment.


import json
import os


def read_file(filename):
    with open(filename, "r") as file:
        data = json.load(file)

    assert "array" in data, "missing the json array key"

    names = data["array"]

    assert isinstance(names, list), "array should be a list"

    return names


def insertion_sort(items):
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1

        while j >= 0 and items[j] > key:
            items[j + 1] = items[j]
            j -= 1

        items[j + 1] = key

    for k in range(len(items) - 1):
        assert items[k] <= items[k + 1], "the list isn't sorted"

    return items


def main():
    filename = input("enter the file name: ")

    dir_of_file = os.path.dirname(__file__)
    file_path = os.path.join(dir_of_file, filename)

    names = read_file(file_path)

    sorted_names = insertion_sort(names)

    for name in sorted_names:
        print(f"\t{name}")


if __name__ == "__main__":
    main()