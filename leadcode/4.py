num=5
spaces=num-1
for ev in range(1,num+1):
    for sp in range(spaces):
        print(' ',end=' ')
    for val in range(ev,0,-1):
        print(val,end=' ')
    print()
    spaces -=1
   