class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Time Complexity: O(n)
        # Space Complexty: O(n)

        seen = set()
        for num in nums:
            if num in seen:
                return True
            else:
                seen.add(num)
        return False
