num=23456
digsum=0
while num!=0:
    rem=num % 10 #last digit and add to digsum
    digsum=digsum+rem
    num=num//10 #to reduce digit leaving last digit
    
print(digsum)