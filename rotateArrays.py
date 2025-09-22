def rotate(nums, k):
    n = len(nums)
    result = [0] * n   # new array

    for i in range(n):
        correct_index = (i + k) % n
        result[correct_index] = nums[i]

    return result
