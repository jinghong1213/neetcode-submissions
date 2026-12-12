class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #res =[]
        #for i in range (len(nums)):
        #    for j in range(i+1,len(nums)):
        #        if nums[i]+nums[j] == target:
        #            res.append(i)
        #            res.append(j)
        #            return res
        #return None

        if not nums:
            return None
        
        seen = {}
        res = []

        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                res.append(seen[diff])
                res.append(i)
                return res
            else:
                seen[num] = i
                
        return None 