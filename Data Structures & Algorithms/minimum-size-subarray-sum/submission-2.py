class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        my_target = 0
        min_length = float("inf")
        left = 0
        for right in range(len(nums)):
            my_target += nums[right]

            while my_target >= target:
                min_length = min(min_length, right - left + 1)
                my_target -= nums[left]
                left+=1

            
        return 0 if min_length == float("inf") else min_length
