class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        res, count = 0, 0
        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
            if nums[i] == 0:
                res = max(res, count)
                count = 0
            # Compare one whole last time
            res = max(res, count)
        return res