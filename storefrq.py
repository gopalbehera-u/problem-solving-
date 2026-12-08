

def storfreq(num):
    n=len(num)
    hashmap={}
    for i in range(n):
        hashmap[num[i]]=hashmap.get(num[i],0)+1


    return hashmap




print(storfreq([12,3,6,6,6,431,1,34,24,22,3,522,245,4,3]))