def max_sum_subarr(arr,k):
    current_sum=0

    for i in range(k):
        current_sum+=arr[i]

    max_sum=current_sum

    for i in range(k,len(arr)):
        current_sum=current_sum-arr[i-k]+arr[i]


        max_sum=max(max_sum,current_sum)

    return max_sum



arr=[3,5,2,8,1]

print(max_sum_subarr(arr,3))