class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        count=2
        ans=[]
        for i in range(0,2):
            for num in nums:
                ans.append(num)
        return ans   