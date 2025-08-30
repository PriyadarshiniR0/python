num=4
dup=num
spaces=0
for line in range (num * 2 - 1,0,-2):
    for sp in range(spaces):
        print(' ',end=' ')
    for col in range(line):
        print(dup,end=' ')
    print()
    spaces+=1
    dup -= 1