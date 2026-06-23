def calculate_average(scores_list):

    total = sum(scores_list)

    average = total / len(scores_list)

    return average


def get_grade(average):

    if average >= 70:
        return "A - Excellent"

    elif average >= 60:
        return "B - Very Good"

    elif average >= 50:
        return "C - Good"

    elif average >= 45:
        return "D - Fair"

    else:
        return "F - Fail"


def rank_students(student_data):

    results = []

    for name, scores in student_data:

        average = calculate_average(scores)

        grade = get_grade(average)

        results.append([name, average, grade])

    # Bubble Sort (Descending)

    for i in range(len(results)):

        for j in range(len(results)-1-i):

            if results[j][1] < results[j+1][1]:

                r