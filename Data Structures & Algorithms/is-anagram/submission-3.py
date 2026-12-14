class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Time Complexity: O(n + m)
        # Space ComplexityL O(1)

        seen = {}
        for char1 in s:
            if char1 not in seen:
                seen[char1] = 1
            else:
                seen[char1] += 1
        for char2 in t:
            if char2 in seen:
                seen[char2] -= 1
            else:
                return False
        for count in seen.values():
            if count != 0:
                return False
        return True
