class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        max_length = 1

        if len(nums) == 0:
            return 0
        
        for val in s:
            if ( val-1 ) in s:
                continue
            length = 1
            while val+1 in s:
                length +=1
                val+=1
            if length > max_length:
                max_length = length
        return max_length
