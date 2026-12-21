    #TypeError & Logical Error

# adet = input("Adet: ")
# print(adet+15)

    #Handling with errors, usage of try except

# while True:
#     try:
#         yas = int(input("Age: "))
#         if yas >= 18:
#             print("Adult.")
#         else:
#             print("Minor.")
#     except ValueError:
#         print("Value error, try again: ")

    #Syntax error

# if 5>3
#     print("Bigger.")

    #Indentation error

# for i in range(3):
# print(i)

    #Name Error

# user_name = "   John doe "
# print(user_ame.strip().title())

    #Attribute error

# text = "Python Java SQL"
# words = text.split()
# #print(words.lower())
# for i in range(len(words)):
#     print(words[i].lower())
# print(list(map(lambda x: x.lower(),words)))
# print([words.lower() for words in words])

    #Index and value error

# while True:
#     try:
#         products =("Pen", "Notebook","Eraser")
#         pick = int(input("Indeks (0-2): "))
#         print(products[pick])            
#     except IndexError:
#         print("Pick item in range: ")
#     except ValueError:
#         print("Please enter a number: ")

    #KeyError

# while True:
#     try:
#         notes = {"ada": 85, "mert": 72}
#         name = input("Name: ").strip().lower()
#         print(notes[name])
#     except KeyError as e:
#         print(f"Error code: {type(e).__name__} \nEnter a valid student name")

    #ZeroDivisionError: If the list is empty, len(list) is zero.

# while True:
#     try:
#         def avg(notes):
#             return sum(notes)/len(notes)
#         notes = list(map(int, input("Please enter notes seperated by space: ").split()))
#         print(avg(notes))
#     except (NameError,ValueError,ZeroDivisionError) as e:
#         print(f"Error: {type(e).__name__}")

    #Type,Index,Value Errors

# recs = [["Ada", "85"], ["Can"],["Ece","none"],["Mert", "70"]]
# result = {}
# for rec in recs:
#     try:
#         result[rec[0]] = int (rec[1])
#     except Exception as e:
#         print(f"Couldn't add {rec[0]}: {type(e).__name__}")
#         continue
# print(result)

    #

