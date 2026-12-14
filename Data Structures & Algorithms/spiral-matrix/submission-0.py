class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # Time Complexity: O(m * n)
        # Space Complexity: O(1)

        top, left = 0, 0
        bottom, right = len(matrix) - 1, len(matrix[0]) - 1
        res = []

        while top <= bottom and left <= right:
            # From left to right
            for col in range(left, right + 1):
                res.append(matrix[top][col])
            top += 1

            # From top to bottom
            for row in range(top, bottom + 1):
                res.append(matrix[row][right])
            right -= 1

            # From right to left
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    res.append(matrix[bottom][col])
                bottom -= 1

            # From bottom to top
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    res.append(matrix[row][left])
                left += 1
            
        return res