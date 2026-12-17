class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_s = {}
        freq_t = {}
        for x in s:
            if x not in freq_s:
                freq_s[x] = 1
            else:
                freq_s[x] += 1
        for i in t:
            if i not in freq_t:
                freq_t[i] = 1
            else:
                freq_t[i] += 1

        return freq_s == freq_t
        