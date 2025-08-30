num=4
dup=num
spaces=0
for sv in range(1,num*2-1,1):
    for  sp in range(spaces):
        print(' ', end=' ')
    for val in range(sv,1):
        print(val,end=' ')
    print()
    spaces+=1
    dup-=1