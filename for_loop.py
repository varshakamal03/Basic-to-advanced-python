usd = [1,2,3,4,0,5,0] # INPLACE # correct method

for k in range(len(usd)): # range(7)[0,1,2,3,4,5,6]
    usd[k]= usd[k]*95
print(usd)


usd = [1,2,3,4,0,5,0]
inr = [] # inr = list() both creates empty list
for k in usd:
    inr.append(k*95)
print(inr)

# while(slow) vs for(very fast)
# while --> event loop(can use true)
# for --> cannot use true


j = (1,2,3,4,5)
for k in j:
    print(k)


usd = [1,2,3,4,0,1,0,3,0,5] # 1usd = 95
for k in usd:
    if k!=0:
        print(k*95)

usd = [1,2,3,4,0,1,0,3,0,5] 
for k in usd:
    if k == 0:
        continue
    else:
        print(k*95)
        
j = 'hello'
for k in j:
    print(k)













