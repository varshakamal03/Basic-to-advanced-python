# PYTHON ASSIGNMENT CAT 1 

# Q1.
# get the IP address as the input from the user and print it as given in the output

# Enter IP Address:  198.1.0.1

# output: 198[.]1[.]0[.]1

IP_address = input('Enter IP Address: ')
print(IP_address.replace('.','[.]'))


# Q2.
# get email id from the user and check whether 

# if it contains the symbol @gmail.com or @outlook.com,  then display    "Valid Email id"
# if it not contain these two mails, then display "We accept only Gmail or Outlook Mail email ids"


Email_id = input('Enter Email id: ')

if Email_id.endswith('@gmail.com') or Email_id.endswith('@outlook.com'):
    print('Valid Email id')
else:
    print('We accept only Gmail or Outlook Mail email ids')


# Q3.
# get the PAN number from the user

# Check the 4th letter

# If the 4th Letter is
# P - then display 'This is a Personal PAN Card'
# C - then display ' This is a Company PAN Card'
# T - then display 'This PAN Card belongs to a Trust'


pan_number = input('Enter pan number: ')
if pan_number[3] == 'P':
    print('This is a Personal PAN Card')
elif pan_number[3] == 'C':
    print('This is a Company PAN Card')
elif pan_number[3] == 'T':
    print('This PAN Card belongs to a Trust')
else:
    print('Unknown PAN Card')


# Q4.
# Get the Annual Salary from the User and calculate the Income tax as per the Slab
# given below

# Annual Income (₹)	Tax Rate
# 0 – 4,00,000	Nil
# 4,00,001 – 8,00,000	5%
# 8,00,001 – 12,00,000	10%
# 12,00,001 – 16,00,000	15%
# 16,00,001 – 20,00,000	20%
# 20,00,001 – 24,00,000	25%
# Above 24,00,000	30%

# This is a Slab based calculation

# Example
# salary - 10 Lakhs
# first 4 Lakhs - NO Tax
# in the remaining 6 Lakhs,
# 4 to 8 Lakhs, that is for 4 lakhs 5% tax, which is 20,000,
# then in the remaining 2 Lakhs comes in the 3rd slab which is 10% tax, so for 2 Lkahs 10% is 20000, 

# So for 10 Lakhs Salary, the income tax is 0+20000+20000=40,000


Annual_salary = int(input('Enter Annual Income: '))
Tax_rate = 0
if Annual_salary <= 400000:
    print('Tax Rate: Nil')
if Annual_salary <= 800000:
    Taxable_rate = Annual_salary - 400000
    Tax_rate = Tax_rate + Taxable_rate*5/100
if Annual_salary <= 1200000:
    Taxable_rate = Annual_salary - 800000
    Tax_rate = Tax_rate + Taxable_rate*10/100
if Annual_salary <= 1600000:
    Taxable_rate = Annual_salary - 1200000  
    Tax_rate = Tax_rate + Taxable_rate*15/100
if Annual_salary <= 2000000:
    Taxable_rate = Annual_salary - 1600000
    Tax_rate = Tax_rate + Taxable_rate*20/100

else:
    Taxable_rate = Annual_salary - 2400000
    Tax_rate = Tax_rate + Taxable_rate*30/100

print(f'Tax Rate:{Tax_rate}')
print(f'balance amount: {Annual_salary-Tax_rate}')






































# NOTE: The last TAX program is a REAL BUSINESS LOGIC, This is the Actual Income Tax calculation in India as of now