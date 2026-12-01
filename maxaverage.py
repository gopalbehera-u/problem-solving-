def maxaverage(num,k):
    current_sum=0


    for i in range(k):
        current_sum+=num[i]

    max_sum=current_sum

    for i in range(k,len(num)):
        current_sum=current_sum-num[i-k]+num[i]

        max_sum=max(max_sum,current_sum)

    return max_sum/k


num=[1, 12,-5,-6,50,3]
k=4

print(maxaverage(num,k))