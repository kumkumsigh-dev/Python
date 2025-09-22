# # 189 Rotate arrays
# we have a arrays [1,2,3,4,5,6],
# K=2 mean rotate time value mean Roatate arrays by given val ue 
nums = [1, 2, 3, 4, 5]
k = 2

def rotate(nums, k: int) -> None:
    n = len(nums)
    for _ in range(k):
        last = nums[-1]
        for i in range(n-1, 0, -1):
            print(nums)
            nums[i] = nums[i-1]
            
        nums[0] = last
    return nums

print(rotate(nums, k=2))





# # Intuition
# <!-- Describe your first thoughts on how to solve this problem. -->

# # Approach
# <!-- Describe your approach to solving the problem. -->

# # Complexity
# - Time complexity:
# <!-- Add your time complexity here, e.g. $$O(n)$$ -->

# - Space complexity:
# <!-- Add your space complexity here, e.g. $$O(n)$$ -->

# # Code
# ```python []
class Solution:
    def rotate(self, nums, k):
        n = len(nums)
        k = k % n   # handle if k > n

        def reverse(start, end):
            while start < end:
                nums[start], nums[end] = nums[end], nums[start]
                start += 1
                end -= 1

        # Step 1: reverse the whole array
        reverse(0, n - 1)
        # Step 2: reverse the first k elements
        reverse(0, k - 1)
        # Step 3: reverse the remaining n-k elements
        reverse(k, n - 1)

# n=len(nums)
# rotate=[0]*n
# for i in range(n):
#     correct_index=(i+k)%n
#     rotate[correct_index]=nums[i]
#     return rotate

# num=[1,2,3,4,5]
# print(rotate(nums,k=2))