class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # can you find all the letters of s inside t ?
        i = 0   # where we are in s
        j = 0   # where we are in t
        while j < len(t) and i < len(s): 
            if t[j] == s[i]:
                i += 1
            j += 1  # we can write it here or in if and else but it will do the same job
        return i == len(s) 

            