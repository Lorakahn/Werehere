    # Print a text x many times

# def print_text():
#     user_input = input("Please enter a text and the copy amount seperated by  -> : ")
#     text = user_input.split("->")[0]
#     x = user_input.split("->")[1]
#     for i in range(int(x)):
#         print(text)
# print_text()

    #Find prime number is given range

# user_input = input("Please enter the range seperated bt a comma: ")
# prime_numbers = []
# a=int(user_input.split(",")[0])
# b=int(user_input.split(",")[1])
# for num in range (a,b):
#     is_prime = True
#     for i in range(2,num):
#         if num%i==0:
#             is_prime = False    
#     if is_prime:
#         prime_numbers.append(num)
# print(prime_numbers)

    #Student grading

# def gradeNote(note):
#     if 100>=note>=85:
#         return "AA"
#     elif 84>=note>=70:
#         return "BB"
#     elif 69>=note>=55:
#         return "CC"
#     elif 54>=note>=45:
#         return "DD"
#     elif 44>=note>=0:
#         return "FF"
#     else: 
#         "Out of scope"

# def studentGrader():
#     note = input("Please enter the mid-terms and finals seperated by comma: ")
#     mid_terms = int(note.split(",")[0])
#     finals = int(note.split(",")[1])
#     student_grade = (mid_terms*0.4)+(finals*0.6)
#     return student_grade

# grade = studentGrader()
# letter = gradeNote(grade)

# if letter == "FF":
#     print(f"You failed. Note: {grade} | Letter: {letter}")
# else:
#     print(f"You passed! Note: {grade} | Letter: {letter}")

