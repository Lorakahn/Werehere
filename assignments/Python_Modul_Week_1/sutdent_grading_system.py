students = {}
while True:
    x = input("Number of students: ")
    if int(x) < 3:
        print("Please enter a number greater than or equal to 3.")
        continue
    for i in range(int(x)):
        name = input(f"Enter the name of student {i+1}: ")
        grades = list(map(float, input(f"Enter the three grades of {name}, separated by spaces: ").split()))
        students[name] = grades
    break
average_grades = {}
for name, grades in students.items():
    average = sum(grades) / len(grades)
    average_grades[name] = average
print("Average grades:", average_grades)
print("highest average grade:", max(average_grades, key=average_grades.get), "with an average of", max(average_grades.values()))