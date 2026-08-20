# FLOW CONTROL : ITERATIONS

while True: #Boolean data
    item = input("Enter Item Name or 0 to exit: ")
    if item == '0':
        break
        print('no one will see me :-(')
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

print('Thanks for purchasing..')









