x = [1,3,5,9,'hi','66','77',39,'hello']
y=0
while y < len(x):
        try:
            ans = x[y] +2
        except TypeError:
            print("Value must be number",x[y])
        else:
            print(x[y],ans)
        y = y+1
        

