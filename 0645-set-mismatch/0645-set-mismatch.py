class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        freq={}
        n=len(nums)
        for ch in nums:
            freq[ch]=freq.get(ch,0)+1
            if freq[ch]==2:
                x=ch
                break
        s=(n*(n+1))//2
        ac=sum(nums)-x
        y=s-ac
        return [x,y]

            

            
      
        
        
        