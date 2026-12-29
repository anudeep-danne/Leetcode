class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        freq={}
        for ch in nums:
            freq[ch]=freq.get(ch,0)+1
        for ch in freq:
            if freq[ch]>1:
                return ch
        