l1 = [1,2,3,4,5,6,7,8]
def sq(n):
    return n**2
    

l3 = list(map(sq.l1))
print(l3)

even = [0]
odd = [0]

for c in l1:
    if c%2 ==0:
        even.append(c)
        
    else:
        odd.append(c)
        
print("even:" ,even)
print("odd:" ,odd)

