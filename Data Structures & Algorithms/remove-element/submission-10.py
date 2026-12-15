class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # Time Complexity: O(n)
        # Space Complexity: O(n)
        
        curr = []
        for i in range(len(nums)):
            if nums[i] != val:
                curr.append(nums[i])
        nums[:len(curr)] = curr
        return len(curr)