class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        result = []

        #create the frequency dictionary
        for val in nums:
            if val not in freq:
                freq[val] = 1
            else:
                freq[val] += 1

        if k == 1:
            return [max(freq, key = freq.get)]
        else:
            while k != 0:
                maxVal = (max(freq, key = freq.get))
                result.append(maxVal)
                freq.pop((max(freq, key = freq.get)))
                k -= 1
            
        return result


        