# FLOW CONTROL : ITERATIONS

x = 0

while x<3:
    item = input("Enter Item Name: ")
    qty = int(input("Enter Quality: "))
    price = int(input("Enter Price: "))

    billamt = qty * price 
    print(billamt) 

    if billamt < 1000:
        discount = 0
        print("No Discount")
    else:
        discount = billamt*10/100  


    print(r"The Bill Amount is: ",billamt)  #raw string
    print(f'Discount Amount:{discount}')   #formatted string
    print(f'Amount to pay: {billamt-discount}')

    x = x + 1 # INCREMENT STATEMENT
print('Thanks for purchasing..')









