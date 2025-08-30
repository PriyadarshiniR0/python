num=5
spaces=0
for sv in range(num,0,-1):
    for sp in range(spaces):
        print(' ',end=' ')
    for val in range(sv,0,-1):
        print(val,end=' ')
    print()
    spaces+= 1