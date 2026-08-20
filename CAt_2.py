# PYTHON ASSIGNMENTS CAT 2.1

# Q1. PAN VALIDATION
# Get pan number from user,
# Validate it with the following;
#     length must be 10 elements
#     first 4 letters must be alphabets
#    4th letter must be any on of these 
#         'P', 'C','F','T'
#     5th to 8th must be numbers
#     last character must be A to Z

# Write this as an Event Loop, if the input is valid, break, otherwise display a message
# 'Invalid Pan, kindly enter again' and the program must ask input again

# Example:

# Enter Pan Number: abcd1144k
# Invalid Pan, Kindly enter again
# Enter Pan Number:

# To solve this, explore methods .isnumeric(), .isalpha()

# while True:
#     pan_number = input("Enter Pan number:").upper()      

#     if (len(pan_number) == 10 and pan_number[0:4].isalpha() and pan_number[4:8].isnumeric() and pan_number[9].isalpha() and (pan_number[3] == 'P' or pan_number[3] == 'C' or pan_number[3] == 'F' or pan_number[3] == 'T')):
#         break
#     else:
#         print("Invalid pan number,kindly enter again..")

# print("Valid pan number")
        


# Q2.

# Remove the duplicate Items from this list, INPLACE,  you have to write a program to remove duplicates, you must not use another list, 

# expected output:
# the same items list must be
# [1,2,3,4,5]

# print(items)

items=[1,2,2,3,4,4,5]
x = 0
while x < len(items):
    if items.count(items[x]) > 1:
        items.remove(items[x])
    x = x+1
print(items)

# Q3.
# price=[100,200,300]
# tax=[18,24,30]

# total each element of the list with the same element of the other list, no methods, only programming.

# Expected outout:

# 118,224,330

x= 0
price=[100,200,300]
tax=[18,24,30]
while x <= 2:
    cost = price[x] + tax[x]
    print(cost)
    x = x+1


# Q4.
# # print ONLY the batch code which has two ##
# bcode=['b##21c','k*#40','m###c5','j*c##q','u######c5']
# OUTPUT:
# b##21c
# j*c##q

bcode=['b##21c','k*#40','m###c5','j*c##q','u######c5']
x = 0
while x < len(bcode):
    if bcode[x].count("#") == 2:
        print(bcode[x])
    x = x+1









