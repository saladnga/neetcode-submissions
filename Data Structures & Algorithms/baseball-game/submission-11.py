class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        res = []
        for operation in operations:
            if operation == "+":
                res.append(res[-1] + res[-2])
            elif operation == "C":
                res.pop()
            elif operation == "D":
                res.append(res[-1] * 2)
            else:
                res.append(int(operation))
        return sum(res)