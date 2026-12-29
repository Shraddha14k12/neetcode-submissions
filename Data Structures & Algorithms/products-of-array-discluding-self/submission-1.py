class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        leftProduct = [1] * len(nums)
        rightProduct = [1] * len(nums)
        resultArr = []

        for i in range(1, len(nums)):
            leftProduct[i] = leftProduct[i-1] * nums[i-1]

        for j in range(len(nums)-2, -1, -1):
            rightProduct[j] = rightProduct[j+1] * nums[j+1]

        for k in range(len(nums)):
            resultArr.append(leftProduct[k] * rightProduct[k])

        return resultArr