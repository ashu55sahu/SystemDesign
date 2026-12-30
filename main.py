def func(nums):
    nums.sort()
    result = []
    for i in range(len(nums)):
        left, right = i+1, len(nums)-1
        while left < right:
            tri_sum = nums[i] + nums[left] + nums[right]
            if tri_sum < 0:
                left+=1
            elif tri_sum >0:
                right-=1
            else:
                triplet = [nums[i], nums[left] , nums[right]]
                if triplet not in result:
                    result.append(triplet)
                left += 1
                right -= 1
    return result
print(func(nums = [-1, 0, 1, 2, -1, -4]))
