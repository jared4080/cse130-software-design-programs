"""
1. Name:
    Jared
2. Assignment Name:
    Lab 02: Authentication
3. Assignment Description:
    This program is ment to extract the data from the json file
    as a dictionary, then use that data to determine whether
    user input is the correct credentials by comparing the indexes
    from the user's input. It will then authenticate them or
    let them know that they aren't authorized to use the system.
4. What was the hardest part? Be as specific as possible.
    The hardest part had to be getting a little familiar with
    opening files again. I also had to make sure that the json file
    could be extracted into a dictonary, then into lists, but I got
    it working after a little while.
5. How long did it take for you to complete the assignment?
    It took me around 1.5 hours in total.
"""


import json
import os


filename: str = "Lab02.json"

dir_of_file = os.path.dirname(__file__)
file_path = os.path.join(dir_of_file, filename)


def main() -> None:
    data: dict = extract_data(file_path)
    
    usernames: list = list(data["username"])
    passwords: list = list(data["password"])

    username_index: int = 0
    password_index: int = 1

    try:
        username: str = input("enter a username: ")
        password: str = input(f"enter the password for {username}: ")
        
        username_index = usernames.index(username)
        password_index = passwords.index(password)
    except ValueError:
        pass
        
    verify_credentials(username_index, password_index)
        

def verify_credentials(index_a: int, index_b: int):
    if index_a == index_b:
        print("you are authenticated!")
    else:
        print("you are not authorized to use the system")


def extract_data(file_path: str) -> dict:
    json_string: str = ""
    
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            json_string = file.read()
    except OSError as error:
        print("couldn't open the json file")
    
    data: dict = []
    
    try:
        data = json.loads(json_string)
    except json.JSONDecodeError:
        print("couldn't decode json file")
    
    return data


if __name__ == "__main__":
    main()