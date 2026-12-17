class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [ [] for i in range( len(nums) + 1 )]
        result = []

        #build the dictionary
        for n in nums:
            if n not in count:
                count[n] = 1
            else:
                count[n] +=1
        
        #place in buckets
        for n, c in count.items():
            freq[c].append(n)

        for i in range(len(freq) -1, 0, -1):
            for n in freq[i]:
                result.append(n)
                if len(result) == k:
                    return result



        

        


        