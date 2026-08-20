# # 1st
# user = [int(k) for k in input("Enter numbers with Comma: ").split(',')]
# reverse_list = user[::-1]
# print(reverse_list)





# # 2nd 

# while True:
#     user_input = input("Enter your numeric Expression(0 to exit): ")
#     if len(user_input) == 1 and int(user_input[0]) == 0:
#         print("Thank you for using this program")
#         break
#     else:
#         a = int(user_input[0])
#         operator = user_input[1]
#         b = int(user_input[2])

#         if operator == "+":
#             print(a + b)
#         elif operator == "-":
#             print(a - b)
#         elif operator == "*":
#             print(a * b)
#         elif operator == "/":
#             print(a / b)
#         else:
#             print("Invalid operator")

# # # 3rd

# user = input("Enter your text: ").split(' ')

# for text in user:
#     if text.isnumeric():
#             print(text)
            
            
# # # 4th

# codes = [1,0,3,2,0,9,0,5]
# non_zero = []
# zero = []
# for k in codes:
#     if k >= 1:
#         non_zero.append(k)
#     if k == 0:
#         zero.append(k)
# non_zero.extend(zero)
# print(non_zero)


















