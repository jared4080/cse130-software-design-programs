import json
import os


filename: str = "Lab02.json"

dir_of_file = os.path.dirname(__file__)
file_path = os.path.join(dir_of_file, filename)


def main() -> None:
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
    
    usernames: list = list(data["username"])
    passwords: list = list(data["password"])

    print(len(usernames))
    print()
    print(len(passwords))

    while True:
        username: str = input("enter a username: ")
        password: str = input(f"enter the password for {username}: ")

        




if __name__ == "__main__":
    main()