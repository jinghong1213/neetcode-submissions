class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        if not nums:
            return None

        #curr, best
        curr = best = nums[0]
        for num in nums[1:]:
            curr = max(num, curr+num)
            best = max(best, curr)

        return best