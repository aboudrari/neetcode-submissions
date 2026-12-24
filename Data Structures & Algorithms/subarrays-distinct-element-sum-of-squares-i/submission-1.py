class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        total = 0
        for i in range(len(nums)):
            seen = set()                  # new set for each start
            for j in range(i, len(nums)):
                seen.add(nums[j])         # add only the new element
                total += len(seen) ** 2   # square the distinct count
        return total

        # for i in range(len(nums)):
        #     for j in range(i, len(nums)):
        #         distinct_vals = set(nums[i : j + 1])
        #         count = len(distinct_vals)
        #         total += count**2
        # return total
