class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        n = len(nums)
        ans = [0] * n * 2
        for i in range(n):
            ans[i], ans[i + n] = nums[i], nums[i]
        return ans