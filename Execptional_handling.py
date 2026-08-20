while True: #Boolean data
    item = input("Enter Item Name or 0 to exit: ")
    if item == '0':
        break
        print('no one will see me :-(')
    qty = input("Enter Quality: ")
    price = input("Enter Price: ")

    try:
        billamt = int(qty) * int(price) 
    except ValueError:
        print('price and qty must be numbers')
    else:
        if billamt < 1000:
            discount = 0
            print("No Discount")
        else:
            discount = billamt*10/100

        print(r"The Bill Amount is: ",billamt)  #raw string
        print(f'Discount Amount:{discount}')   #formatted string
        print(f'Amount to pay: {billamt-discount}')

print('Thanks for purchasing..')


# # we can also use is.numeric() instead of try execpt else in this case

if qty.isnumeric() and price.isnumeric():
    print(billamt = int(price)*int(qty))
else:
    print('Price and quantity must be numbers')


x = '999' # Numeric string
y = 'zzsfgfgjngf' # Alpha string
m = '999abc' # Alpha numeric string
z = 'asdf876^&' # ascii string

print(x.isnumeric())
print(y.isalpha())
print(m.isalnum())
print(z.isascii())


