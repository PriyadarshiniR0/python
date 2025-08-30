num=5
dup=1
spaces=num - 1
for line in range (1,num*2,2):
    for sp in range(spaces):
        print(' ',end=' ')
    for col in range(line):
        print(dup,end=' ')
    print()
    spaces-=1
    dup += 1