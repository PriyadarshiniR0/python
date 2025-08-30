def rev(val,res):
    if val==0:
        return 0
    res= val%10
    return res*10+rev(val//10,res+)
num=153
rev(num)