class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        result = []
        for i in nums:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1
        
        buckets = [ [] for _ in range(len(nums)+1) ]
        for number,count in freq.items():
            index = count
            buckets[index].append(number)

        for i in range(len(buckets) - 1, -1, -1):
            current_bucket = buckets[i]
            for num in current_bucket:
                if len(result) == k:
                    return result
                else:
                    result.append(num)
            
        return result

        


        
        