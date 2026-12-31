class Solution:
    def average(self, salary: list[int]) -> float:
        salary.remove(min(salary))
        salary.remove(max(salary))
        tot=sum(salary)/len(salary)
        return tot
        
        