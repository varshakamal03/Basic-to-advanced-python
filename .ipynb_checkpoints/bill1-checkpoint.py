item = input("Enter Item Name: ")
qty = int(input("Enter Quality: "))
price = int(input("Enter Price: "))

billamt = qty * price 
print(billamt) 

if billamt < 1000:
    print("No Discount")
elif billamt >= 1000 and billamt < 5000: # if <relational expression>
    discount = billamt*10/100  # True, if block
else:
    discount = billamt*15/100  # False, else block

print(r"The Bill Amount is: ",billamt)  #raw string
print(f'Discount Amount:{discount}')   #formatted string
print(f'Amount to pay: {billamt-discount}')