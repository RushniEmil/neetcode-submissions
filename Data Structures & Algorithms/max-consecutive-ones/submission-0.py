class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maximum=counter=0
        for n in nums:
            if n:
                counter+=1
            else:
                counter=0
            maximum= max(maximum, counter)
        return maximum 

            