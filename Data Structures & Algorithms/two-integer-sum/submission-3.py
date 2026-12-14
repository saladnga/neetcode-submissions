class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        pairs = {}
        for i, num in enumerate(nums):
            difference = target - num
            if difference in pairs:
                return [pairs[difference], i]
            pairs[num] = i
        return