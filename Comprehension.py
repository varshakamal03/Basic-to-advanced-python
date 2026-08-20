# # If comprehension

x = 10
y = 20

print(x) if x>y else print(y)

x = 10
y = 20

print('Equal') if x == y else print(x) if x>y else print(y)

# # LIST COMPREHENSION

usd = [1,2,3,4,0,1,0,3,0,5]

inr=[k*95 for k in usd]
print(inr)


usd = [1,2,3,4,0,1,0,3,0,5]

[k*95 if k!=0 else k for k in usd] #Conditional comprehension

usd = [1,2,3,4,0,1,0,3,0,5]
[k*95 for k in usd if k!=0] # Filterd comprehension

j =['hi','hello','how','are','you']

[len(k) for k in j]




























