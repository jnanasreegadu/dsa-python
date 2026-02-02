#problem: concatenation of array
#platform: Leetcode
#Time : O(n) 
#Space : O(n)
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        result=[]
        n=len(nums)
        for i in range(2):
            for j in range(n):
                result.append(nums[j])
        return result
#Time: O(n)
#space : O(n)
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return 2*nums
        
        
