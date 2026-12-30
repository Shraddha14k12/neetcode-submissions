class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen =  set()
        count = 0
        for num in nums:
            if num not in seen:
                seen.add(num)
            elif num in seen:
                count = count +1
        if count > 0 :
            return True
        else: 
            return False