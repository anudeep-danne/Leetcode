class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        unique=sorted(set(nums),reverse=True)
        if len(unique)>=3:
            x=unique[2]
        else:
            x=max(unique)
        return x


    
        