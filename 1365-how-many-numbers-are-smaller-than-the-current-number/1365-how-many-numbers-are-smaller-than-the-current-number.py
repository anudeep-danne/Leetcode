class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        sorted_no=sorted(nums)
        return [sorted_no.index(num) for num in nums]
        