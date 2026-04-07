# 1. Name:
#      Jared
# 2. Assignment Name:
#      Lab 06: Image Compression
# 3. Assignment Description:
#      This program is designed to decompress an image. It starts off by asking for a file name,
#      reading that file, and extracting data. The program then goes through the process of
#      creating rows and columns by essentially filling up the array with place holder values.
#      we then decompress the image using an algorithm that decides whether we should contain
#      a blank space, or fill up spaces depending on values in the file specified by the user.
#      Finally, the results are printed using a combination of for loops because we are attempting
#      to print both the rows, and colums of the image.
# 4. Algorithmic Efficiency
#      -Identify the algorithmic efficiency and tell why it is as you say it is-
#      We can tell that the loop inside the print result function is a quadratic time
#      big O O(n^2) by recognizing that we are making 2 lists to form a grid. This loop isn't
#      very efficent, and can have lots of steps before it is finished looping. Throughout the
#      program we are using quadratic time for the most part, which can be pretty slow compared
#      to other big Os, but we use this one since we are trying to make a rectangular canvas for
#      an image.
# 5. What was the hardest part? Be as specific as possible.
#      I started off by reasearching more about the big O and looked to understand more
#      about efficency for a little while. After I had a good idea of how that worked,
#      I went onto making the design for the code, but also looked to write the actual code
#      while designing. I just found it hard at times, because I would write pesudocode that
#      I thought would work, but didn't actually test it before hand with real code, so that's
#      why I went back and forth, but other than that, it wasn't too bad. I just needed to make
#      sure to take everything one step at a time, and figure things out as I go.
# 6. How long did it take for you to complete the assignment?
#      In total, I would say it took about 5 hours.


import json
import os


filename = input("enter a file name you would like to decompress: ")

dir_of_file = os.path.dirname(__file__)
file_path = os.path.join(dir_of_file, filename)

file = open(file_path, "r")
image_text = file.read()
file.close()


image_json = json.loads(image_text)
image_data = image_json["data"]
num_rows = image_json["num_rows"]
num_columns = image_json["num_columns"]

image = []


def main():
    create_rows_columns()
    decompress()
    print_result()


def create_rows_columns():
    for row in range(num_rows):
        current_row = []
        for column in range(num_columns):
            current_row.append(False)
        image.append(current_row)


def decompress():
    for column in range(num_columns):
        blank_space = True
        row = 0

        for run in image_data[column]:
            for i in range(run):
                image[row][column] = blank_space
                row += 1
            blank_space = not blank_space


def print_result():
    for row in range(num_rows):
        for column in range(num_columns):
            if image[row][column]:
                print("$", end="")
            else:
                print(" ", end="")
        print()


if __name__ == "__main__":
    main()