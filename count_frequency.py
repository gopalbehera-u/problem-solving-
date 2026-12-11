def count_frequency(num):
    count={}
    while num!=0:
        lastdigit=num%10
        count[lastdigit]=count.get(lastdigit,0)+1
        num=num//10
    return count



print(count_frequency(2042))
