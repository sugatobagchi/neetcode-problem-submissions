class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        m = {}
        for n in nums:
            if n not in m:
                m[n] = 1
            else:    
                m[n] += 1
            if m[n] > 1:
                return True
        
        return False