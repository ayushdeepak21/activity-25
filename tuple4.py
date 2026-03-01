tuple1 = (1,2,1)
e = len(tuple1)-1
s = 0
while(s<e):
    if(r[s]!=r[e]):
        return False
    s=s+1
    e=e+1
return True



if(palindron(r)):
    print("The number is Flip Flop or palindron")
else:
    print("The number is not Flip Flop or palindron")
            