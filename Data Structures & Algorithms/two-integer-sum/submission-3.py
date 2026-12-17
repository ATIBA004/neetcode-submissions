class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        mp = {}

        for index, val in enumerate(nums):
            
            difference = target - val
            if difference in mp:
                return [mp[difference] , index]
            else:
                mp[val] = index


        