num=10
facout=0
for den in range(1,num+1):
    if num%den==0:
        facout+=1
if facout==2:
    print('Prime No')
else:
    print('Not Prime ')