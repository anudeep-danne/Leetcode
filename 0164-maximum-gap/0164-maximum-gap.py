class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        a=[]
        nums.sort()
        for i in range(len(nums)-1):
            a.append(nums[i+1]-nums[i])
        if a:
            return max(a)
        else:
            return 0
        

        