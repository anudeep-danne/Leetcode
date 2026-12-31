class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        n=len(nums)
        l=[]
        for i in range(n):
            count=0
            for j in range(n):
                if(j!=i and nums[j]<nums[i]):
                    count+=1
            l.append(count)
        return l
            


        