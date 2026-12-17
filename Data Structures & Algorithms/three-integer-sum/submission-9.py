class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()

        for i, a in enumerate(nums):
            if i > 0 and a == nums[i-1]:
                continue
            l_ptr, r_ptr = i+1, len(nums) - 1
            
            while l_ptr < r_ptr:
                ThreeSum = a + nums[l_ptr] + nums[r_ptr]
                if ThreeSum < 0:
                    l_ptr += 1
                if ThreeSum > 0:
                    r_ptr -= 1
                if ThreeSum == 0:
                    result.append([a, nums[l_ptr], nums[r_ptr]])
                    l_ptr += 1
                    while nums[l_ptr] == nums[l_ptr - 1] and l_ptr < r_ptr:
                        l_ptr +=1
        return result

                
        