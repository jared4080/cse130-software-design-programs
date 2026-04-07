# 1. Name:
#      Jared
# 2. Assignment Name:
#      Lab 10: Number of Days
# 3. Assignment Description:
#      This is a program that calculates the number of days between 2 dates.
#      It uses loops to cycle through the days, months, years, and matches how many
#      days are in that month with an array then adds the days to a total.
#      When all of those calculations are complete, it will then subtract the start date days from
#      the end date's days to find the differce (the number of days inbetween those dates).
# 4. What was the hardest part? Be as specific as possible.
#      This program was a lot more difficult to program than most of the other ones.
#      I would say the hardest part was understanding how the loops should work to calculate
#      exactly how many days were in each date.
# 5. How long did it take for you to complete the assignment?
#      This assignment took about 110 minutes to complete


days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def is_leap_year(year: int):
    assert isinstance(year, int), "year should be an intager"
    return year % 4 == 0


def find_days_in_month(month: int, year: int):
    num_of_days: int = days[month - 1]
    if month == 2 and is_leap_year(year):
        num_of_days += 1
    return num_of_days


def convert_date_to_days(day: int, month: int, year: int) -> int:
    assert isinstance(year, int), "year isn't an intager"
    assert year >= 1753, "the year should be 1753 or later"
    
    assert month > 0, "month is less than 1"
    assert month < 13, "month is greater than 12"
    assert day > 0, "day is less than 1"

    assert day <= find_days_in_month(month, year), "day is greater than the number of days for a month"
    total: int = 0

    for y in range(1753, year):
        total += 366 if is_leap_year(y) else 365
    for m in range(1, month):
        total += find_days_in_month(m, year)
    total += day
    return total


def days_between(start_month: int, start_day: int, start_year: int, end_month: int, end_day: int, end_year: int):

    start_total = convert_date_to_days(start_day, start_month, start_year)
    end_total = convert_date_to_days(end_day, end_month, end_year)

    assert start_total <= end_total, "end date comes before start date"

    return f"the days between {start_month}/{start_day}/{start_year} and {end_month}/{end_day}/{end_year} is {end_total - start_total}"


if __name__ == "__main__":
    result = days_between(1, 9, 2001, 5, 27, 2028)
    print(result)