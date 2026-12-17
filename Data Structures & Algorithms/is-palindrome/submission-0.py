class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        clean_s = ""
        for i in s:
            if i.isalnum():
                clean_s += i
            else:
                continue
        reverse_clean_s = ""
        for i in range(len(clean_s)-1, -1, -1):
            reverse_clean_s += clean_s[i]
        
        if clean_s == reverse_clean_s:
            return True
        else:
            return False

        