def get_grades():
    """
    the function will receive inputted grades from user
    :return: print of sum, len and the maximum of grades
    """
    grades_list = []
    while True:
        try:
         grade = int(input("enter grade between 0 to 100 or -999 to exit: "))
        except ValueError or TypeError as e:
         print("please enter a number and not letters", e)
         continue
        if grade == -999:
            if len(grades_list) == 10:
                break
            print(f"please enter at least 10 valid grades. keep entering, you have entered {len(grades_list)} so far")
            continue
        if 0 <= grade <= 100:
         grades_list.append(grade)
        else:
         print("input valid number")

    print("Number of valid grades:", len(grades_list))
    print("Class average:", sum(grades_list) / len(grades_list))
    print("Highest grade:", max(grades_list))
get_grades()