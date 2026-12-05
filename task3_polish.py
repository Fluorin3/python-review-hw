def filter_even(nums):
    res = []
    for i in nums:
        if i % 2 == 0:
            res.append(nums[i])
    return res