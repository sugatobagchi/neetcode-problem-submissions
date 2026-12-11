class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        if nums == None:
            return 0
        num = []    
        ans = len(nums)
        for i in range(len(nums)):
            if nums[i] == val:
                ans -= 1
            else:
                num.append(nums[i])
        nums[:] = num
        return ans