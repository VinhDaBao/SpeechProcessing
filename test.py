a = [0,1,2,0]
S = 21
all = S  + sum(a)
sl = all // len(a)
print([ sl - a[i] for i in range(len(a))])