class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count1 = {}
        count2 = {}
        if len(s) != len(t):
            return False
        for ch1 in s:
            if  ch1 not in count1 :
                count1[ch1] = 1
            else :
                count1[ch1] += 1
        for ch2 in t :
            if ch2 not in count2 :
                count2[ch2] = 1
            else :
                count2[ch2] += 1

        return count1 == count2
         