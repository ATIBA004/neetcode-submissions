class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        #pick first position:
        for i in range(len(nums)):
            if (i != 0 and nums[i] == nums[i-1] ):
                continue
            target = -1 * nums[i]
            left_ptr = i + 1
            right_ptr = len(nums) - 1
            # use two pinters to find the remaining two values
            while left_ptr < right_ptr:
                #if we find a triple with this i
                if nums[left_ptr] + nums[right_ptr] == target:
                    result.append( [ nums[i], nums[left_ptr], nums[right_ptr] ] )
                    left_ptr += 1
                    right_ptr -= 1
                    while left_ptr < right_ptr and nums[
                     left_ptr] == nums[left_ptr -1]:
                        left_ptr += 1
                    while left_ptr < right_ptr and nums[ 
                    right_ptr] == nums[right_ptr + 1]:
                        right_ptr -= 1
                elif nums[left_ptr] + nums[right_ptr] < target:
                    left_ptr += 1
                elif nums[left_ptr] + nums[right_ptr] > target:
                    right_ptr -= 1
                 
        return result
