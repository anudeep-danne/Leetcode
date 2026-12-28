class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        sum=0
        freq={}
        for ch in nums:
            freq[ch]=freq.get(ch,0)+1
        for ch in freq:
            if freq[ch]==1:
                sum+=ch
        return sum
        


        