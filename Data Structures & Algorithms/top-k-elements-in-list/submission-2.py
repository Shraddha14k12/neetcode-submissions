class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        result = []
        bucket = []

        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        for i in range(len(nums)+ 1):
            bucket.append([])

        for num in freq:
            count = freq[num]
            bucket[count].append(num)
        
        for i in range(len(bucket)-1, 0, -1):
            for num in bucket[i]:
                result.append(num)

                if len(result) == k:
                    return result
