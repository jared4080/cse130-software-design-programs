# 1. Name:
#      Jared
# 2. Assignment Name:
#      Monopoly Program
# 3. Assignment Description:
#      This is a program that was created using the flowchart created earlier that was
#      made to show the flow of a monopoly program.
# 4. What was the hardest part? Be as specific as possible.
#      Was it an aspect of the problem you are to solve?
#           figuring out how to nest the if statements correctly through carefully going through
#           the diagram, assignment, and breaking things down. Sometimes it feels very difficult
#           putting all of this together, because the design didn't feel structured super well initially
#           It was mostly just difficult to keep track of the if statements, and where they should
#           be at times.
# 5. How long did it take for you to complete the assignment?
#      It took about an hour and 30 minutes to complete everything.


def main():
    color_group = input("Do you own all the green properties? (y/n) ")

    pacific_house_amount = int(input("What is on Pacific Avenue? (0:nothing, 1:one house, ... 5:a hotel) "))
    carolina_house_amount = int(input("What is on North Carolina Avenue? (0:nothing, 1:one house, ... 5:a hotel) "))
    pennsylvania_house_amount = int(input("What is on Pennsylvania Avenue? (0:nothing, 1:one house, ... 5:a hotel) "))

    house_availability = int(input("How many houses are there to purchase? "))
    hotel_availability = int(input("How many hotels are there to purchase? "))
    
    cash_amount = float(input("How much cash do you have to spend? "))

    HOTEL_COST: float = 200.0
    HOUSE_COST: float = 200.0
    HOUSES_NEEDED: int = 4

    if color_group.lower() != "y":
        print("You cannot purchase a hotel until you own")
        print("         all the properties of a given color group.")
        return

    if pennsylvania_house_amount == 5:
        print("You cannot purchase a hotel if the property already has one.")
        return

    if carolina_house_amount == 5 and pennsylvania_house_amount == 4:
        print("Swap North Carolina's hotel with Pennsylvania's 4 houses.")
        return

    if pacific_house_amount == 5 and pennsylvania_house_amount == 4:
        print("Swap Pacific's hotel with Pennsylvania's 4 houses.")
        return

    if hotel_availability <= 0:
        print("There are not enough hotels available for purchase at this time.")
        return

    houses_to_buy = max(0, HOUSES_NEEDED - pennsylvania_house_amount)

    if house_availability < houses_to_buy:
        print("There are not enough houses available for purchase at this time.")
        return

    total_cost = HOTEL_COST + houses_to_buy * HOUSE_COST

    if cash_amount < total_cost:
        print("You do not have sufficient funds to purchase a hotel at this time.")
        return

    print(f"This will cost ${total_cost}.")

    if houses_to_buy > 0:
        print(f"Purchase {houses_to_buy} house(s) and 1 hotel.")
        print(f"Put {houses_to_buy} house(s) on Pennsylvania.")
        print("Upgrade Pennsylvania to a hotel and return houses to the bank.")
    else:
        print("Purchase 1 hotel.")
        print("Put 1 hotel on Pennsylvania and return any houses to the bank.")


if __name__ == "__main__":
    main()
