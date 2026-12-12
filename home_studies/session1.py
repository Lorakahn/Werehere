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

    # Cube with loop
 
# my_list = [2,4,6,8,9]
# cubes = [number**3 for number in my_list]
# print (cubes)

    #Cube with map

# my_list = [2,4,6,8,9]
# def cube (number):
#     return number **3
# cubes = list(map(cube, my_list))
# print (cubes)

    #Filter with map

# names = ["sena", "onder", "ferudin", "sezer", "Ahmet", "Enes"]

# long_names = [name for name in names if len(name) >4]

# def isLongName(name):
#     if len(name) >4:
#         return name
    
# print(list(map(isLongName,names)))

    #Odd numbers with loop
# numbers = [3,6,9,12,15]
# odd_numbers = [number for number in numbers if number%2!=0]
# print(odd_numbers)

    #Odd numbers with filter

# numbers = [3,6,9,12,15]
# def isOdd(number):
#     return number%2!=0

# print(list(filter(isOdd,numbers)))

    # lambda
# numbers = [4,2,5,7,9]

# func = lambda number  : number **3

# print (func(5))
# print (list(map(func, numbers)))

    # Lambda usage 

# rate = 50 #Dolar kuru

# cars = [
#     ("Car1", 1500000,0),
#     ("Car2", 0,13000),
#     ("Car3", 1800000,0),
#     ("Car4", 0,9000)
# ]

# print(list(filter(lambda car : car[1]>170000 if car[1]!=0 else car[2]*rate > 1500000,cars)))

    #Using a dict with lambda function

# my_dict = {
#     "001":"Yakup",
#     "002":"Hasan",
#     "003":"Mehmet",
#     "004":"Onder",
#     "005":"Enes"
# }

# list(map(lambda value: print(value), my_dict.values()))


    #Average of a list with lambda function

# numbers = [1,2,3,4,5]

# avg = lambda num : sum(numbers)/len(numbers) 

# print(avg(numbers))

    #Odd number filter

# my_list = [1,2,3,4,5]
# print(list(filter((lambda num : num%2!=0) , my_list)))

    #Positive intigers with lambda

# numbers = [-2,-1,0,1,2]

# print(list(filter(lambda num : num>0,numbers)))

    #Sort list by tuple
# unsorted_list = [('English', 88), ('Science', 90), ('Maths', 97), ('Social sciences', 82)]

# print(sorted(unsorted_list, key=lambda item: item[1], reverse=True))

    #Sqrt with math lib

# import math
# numbers = [9, 16, 25, 36, 144]

# print(list(map(lambda x : math.sqrt(x),numbers )))

    #Odd or even with map

# numbers = [1, 2, 3, 4, 5]
# print(list(map(lambda x : "Cift" if x%2==0 else "Tek",numbers)))

    #Reduce 

# from functools import reduce

# num_list = [1,2,3,4,5,6]
# multiplied = reduce(lambda x, y: x * y, num_list)

# print(multiplied)

