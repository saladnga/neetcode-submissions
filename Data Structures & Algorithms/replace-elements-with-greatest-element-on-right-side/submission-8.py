class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        res = [0] * len(arr)
        maxRight = -1
        for i in range(len(arr) - 1, -1 , -1):
            res[i] = maxRight
            maxRight = max(maxRight, arr[i])
        return res