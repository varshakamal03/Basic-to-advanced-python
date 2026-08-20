# Modular programming

import my_functions as mf
item = input('Enter Item: ')
price = input('Enter Price: ')
qty = input('Enter Qty: ')

price,qty = float(price),int(qty)

billamt = price*qty

discount = mf.calc_discount(billamt)
taxamt = mf.calc_gst(billamt,5)

print(f'Bill Amount:{billamt}\nDiscount:{discount}')
print(f'Tax Amount:{taxamt}')
print(f'To pay:{billamt-discount+taxamt}')

# Maths package --> Collection of modules