class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        count = 0
        for k in nums:
            if k != val:
                nums[count] = k
                count += 1

        return count