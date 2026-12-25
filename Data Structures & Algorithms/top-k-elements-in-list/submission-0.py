class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}

        for num in nums:
            if num not in dic:
                dic[num] = 1
            else:
                dic[num] += 1   

        sorted_keys = sorted(dic, key = dic.get, reverse = True)
        result = sorted_keys[:k]

        return result