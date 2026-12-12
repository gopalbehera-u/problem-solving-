

def mostfrequent_digit(num):
    freq={}
    count=0
    while num!=0:
        lst=num%10
        freq[lst]=freq.get(lst,0)+1
        num=num//10
    for key,value in freq.items():
        if value>count:
            count=value
        if value==count:
            return min(key,key)
