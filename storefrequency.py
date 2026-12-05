


def freqnum(num):
    freq={}
    for i in range(len(num)):
        if num[i]  in freq:
            freq[num[i]]+=1
        else:
            freq[num[i]]=1
    return freq 




print(freqnum([1,2,4,4,5,6,3,1,1,1]))