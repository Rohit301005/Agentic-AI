# temp = 35
# if temp > 30:
#     print("warm")
# elif temp > 20:
#     print("its nice")
# else:
#     print("cold")

# print("done")



# age = 22

# # if age >= 18:
# #     message = "Eligible "
# # else:
# #     message = "Not eligible"

#     # same as above

# message = "Eligible " if age >= 18 else "Not eligible"
# print(message)


# high_income = True
# good_credit = True
# student = True

# if high_income and good_credit:
#     print("Eligible for loan")
# else:
#     print("Not eligible for loan")


# if high_income or good_credit:
#     print("Eligible for loan")
# else:
#     print("Not eligible for loan")

# if not student:
#     print("Eligible for loan")


# if 18 <= age < 65:
#     print("Eligible")




# loops

# for
# for number in range(3):
#     print("Attempt", number + 1, number + 2, number + 3)

count = 0
for i in range(1,10):
    if i % 2 == 0:
        count += 1
        print(i)
print(f'we have {count} even numbers')

    