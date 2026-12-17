class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        #frequency of each letter in each string
        freq_s = {}
        freq_t = {}

        #build the freq dictionary for s
        for i in range(len(s)):
            if s[i] not in freq_s:
                freq_s[ s[i] ] = 1
            else:
                freq_s[ s[i] ] += 1

        #build the freq dictionary for t
        for i in range(len(t)):
            if t[i] not in freq_t:
                freq_t[ t[i] ] = 1
            else:
                freq_t[ t[i] ] += 1

        return freq_s == freq_t

        