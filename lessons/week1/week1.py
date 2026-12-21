    # Determine the sign of the number

# x = input("Enter a number")
# if int(x)<0:
#     print("Number is negative")
# elif int(x)>0:
#     print("Number is positive")
# else: 
#     print("Number is zero")

    # Print the text vertically

# text = input("Enter a text: ")
# for x in text:
#     print(x) 

    # Print the text vertically

# text = input("Enter a text: ")
# i=0
# while i<len(text):
#     print(text[i])
#     i+=1

    # Divisible by 3 and 4

# for x in range(1,100):
#     if x%3==0:
#         if x%4==0:
#             print(x)
# for x in range(1,100):
#     if x%3==0 and x%4==0:
#         print(x)

    # Guess Game

# key = 7
# counter = 0
# while True:
#     guess = input("Guess the number: ")
#     counter+=1
#     if int(guess) == key:
#         print("Correct! It took you",counter,"guesses!")
#         break
#     else:
#         print("Try Again!")

    # Students and their ages

# students = ["Ali", "Veli", "Mehmet"]
# ages = [14,15,16]
# for i in range(len(students)):
#     print(students[i],"-",ages[i])

    # Square of even numbers between 1-20

# sq_num = []
# for i in range(1,20):
#     if i %2 == 0:
#         sq_num.append(i**2)
# print(sq_num)

    # List - Set conversion

# students = ["Ali", "Veli", "Mehmet", "Ali"]
# print(type(students))
# students_set = set(students)
# print(type(students_set))

    # Word analysis

# x = input("Please enter a sentence: ")
# char_count = len(x)-x.count(" ")
# word_count = len(x.split())
# unique_words = len(set(x.split()))
# longest_word = max(x.split(),key=len)
# for i in range(len(x.split())):
#     if len(x.split()[i])>len(long):
#         long = x.split()[i]
# print("The longest word is:",long)
# print("The longest word is:",longest_word)
# print("Character count is:",char_count)
# print("Word count is:",word_count)
# print("There are",unique_words,"unique words")

    #Adding items to a dict

# a_dict = {"Name":[],"Age":[]}
# students = int(input("please enter the amount of students: "))
# for i in range(students):
#     user_input = input("Please enter the name and age seperated by a space: ").split()
#     a_dict["Name"].append(user_input[0])
#     a_dict["Age"].append(user_input[1])
# print(a_dict)
