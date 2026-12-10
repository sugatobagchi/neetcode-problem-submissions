class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if strs == None:
            return ""
        strs.sort()
        ans = strs[0]

        for i in range(len(strs[0])):
            for s in strs:
                if s[i] != strs[0][i]:
                    return s[:i]
            i += 1
        
        return ans