def flip_pairs(nums):
    copy = nums[:]
    for i in range(0, len(copy)-1, 4):
        copy[i], copy[i + 1] = copy[i + 1], copy[i]
        
    return copy