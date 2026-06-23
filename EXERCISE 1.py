def analyze_age(dob_tuple):

    day, month, year = dob_tuple

    today_day = 23
    today_month = 6
    today_year = 2026

    years = today_year - year
    months = today_month - month
    days = today_day - day

    if days < 0:
        months -= 1
        days += 30

    if months < 0:
        years -= 1
        months += 12

    if years <= 12:
        stage = "Child"

    elif years <= 19:
        stage = "Teen"

    elif years <= 35:
        stage = "Young Adult"

    elif years <= 59:
        stage = "Adult"

    else:
        stage = "Senior"

    report = (
        f"Age: {years} years, "
        f"{months} months, "
        f"{days} days\n"
        f"Life Stage: {stage}"
    )

    return report


def compare_ages(person_list):

    oldest = person_list[0]
    youngest = person_list[0]

    for person in person_list:

        name, dob = person

        if dob[2] < oldest[1][2]:
            oldest = person

        if dob[2] > youngest[1][2]:
            youngest = person

    print("\nOldest Person:", oldest[0])
    print("Youngest Person:", youngest[0])


family = [
    ("Grandpa", (20, 4, 1950)),
    ("Dad", (10, 5, 1968)),
    ("Mom", (15, 9, 1972)),
    ("Vivian", (15, 8, 2005)),
    ("Brother", (7, 11, 2012))
]

for name, dob in family:

    print("\n====================")
    print("Name:", name)
    print(analyze_age(dob))

compare_ages(family)