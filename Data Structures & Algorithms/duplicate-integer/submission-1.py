class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # solution : 1
        # nums = sorted(nums)
        # for i in range(len(nums) - 1):
        #     if nums[i] == nums[i + 1]:
        #         return True
        # return False
        # solution : 2
        seen = set()
        for num in nums:
            if num in seen:
                return True 
            seen.add(num)
   
        return False
