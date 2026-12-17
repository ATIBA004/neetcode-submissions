class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        lpnt, rpnt = 0 , len(numbers)-1
        two_sum = [] 
        while lpnt < rpnt:

            if numbers[lpnt] + numbers[rpnt] < target:
                lpnt += 1
            elif numbers[lpnt] + numbers[rpnt] > target:
                rpnt -= 1
            elif numbers[lpnt] + numbers[rpnt] == target:
                two_sum = [lpnt+1, rpnt+1]
                break

        return two_sum





        
        
        