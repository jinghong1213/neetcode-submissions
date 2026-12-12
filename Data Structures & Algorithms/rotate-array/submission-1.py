class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k %= n      #get remainder only, example k = 4 % 8 = 4, to handle cases where k is larger than array length
        
        def reverse(left, right):
          while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

        reverse(0, n - 1) #Reverse the whole array:[5, 4, 3, 2, 1]
        reverse(0, k - 1)   #Fix the first k elements (0..1):[4, 5, 3, 2, 1]
        reverse(k, n - 1)   #Fix the remaining elements (2..4):[4, 5, 1, 2, 3]

        