# 1. Name:
#      Jared
# 2. Assignment Name:
#      Lab 13: Power
# 3. Assignment Description:
#      This program is designed to calculate the maximum average power over a specific duration.
#      The duration is shown by the window size variable. The program gets an array from a file
#      that the user chooses, then it will go through to calculate the average efficency.
# 4. What was the hardest part? Be as specific as possible.
#      I would say that the hardest part in creating this program was understanding how things function
#      and in what order. It wasn't too hard to figure out though, especially since I already had the design
#      created beforehand.
# 5. How long did it take for you to complete the assignment?
#      It took me about 55 minutes to complete everything


import json
import os


def get_list_from_file(file_name) -> list:

    dir_of_file = os.path.dirname(__file__)
    file_path = os.path.join(dir_of_file, file_name)

    assert os.path.exists(file_path), f"""the file "{file_name}" doesn't exist"""

    with open(file_path, "r") as file:
        data = json.load(file)

    assert "array" in data, "missing the json array key"

    list_from_file = data["array"]

    assert isinstance(list_from_file, list), "array should be a list"

    return list_from_file


def calculate_power() -> float:
    file_name = input("enter the file name: ")

    numbers_list: list = get_list_from_file(file_name)
    
    window_size: int = 1000
    largest_average: int = 0

    assert len(numbers_list) >= window_size, "list is smaller than the window size"
    assert window_size > 0, "window size must be greater than 0"

    window_sum: float = sum(numbers_list[:window_size])

    for i in range(len(numbers_list) - window_size - 1):
        current_average: float = window_sum / window_size

        window_sum = window_sum - numbers_list[i] + numbers_list[i + window_size]

        if current_average > largest_average:
            largest_average = current_average
        
    return largest_average


def main() -> None:
    print(calculate_power())


if __name__ == "__main__":
    main()