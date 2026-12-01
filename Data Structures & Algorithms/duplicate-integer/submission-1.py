class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
      l_nums=len(nums)
      set_of_num=set(nums) 
      l_set_of_nums=len(set_of_num)
      if l_nums>l_set_of_nums:
        return True
      else:
        return False