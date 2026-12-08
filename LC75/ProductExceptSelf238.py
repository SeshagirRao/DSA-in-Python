"""
def productExceptSelf(nums:list):
    right_prod =1
    left_prod = 1
    final_prod = 1
    answer=[]
    for i in range(0,len(nums)):
        for j in range(i+1,len(nums)):
            right_prod = right_prod * nums[j]
        for j in range(0,i): #my biggest doubt is here, will it include the 0th ele also ?
            left_prod = left_prod * nums[j]
        final_prod = right_prod * left_prod
        right_prod =1
        left_prod = 1
        answer.append(final_prod)
    return answer

"""
def productExceptSelf(nums):
    n = len(nums)
    left = [1] * n
    answer=[]
    for i in range( 1,n ):
        left[i] = left[i-1] * nums[i-1]
    right = [1] * n
    for i in range(n-2,-1,-1):
        right[i] = right[i+1]*nums[i+1]
    for i in range(n):
        answer.append(left[i]*right[i])
        #answer = left * right   - why this doesnt work ?
    return answer      # temporary, just to check

print(productExceptSelf([2, 3, 4, 5]))   # should print [1, 2, 6, 24]
print(productExceptSelf([1, 2, 3, 4]))        # [24, 12, 8, 6]
print(productExceptSelf([-1, 1, 0, -3, 3]))   # [0, 0, 9, 0, 0]
print(productExceptSelf([2, 3]))              # [3, 2]
