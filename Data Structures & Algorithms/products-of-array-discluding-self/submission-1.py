class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        maxProduct = 1
        output = []
        zeroCount=0

        for n in nums:
            if n == 0:
                zeroCount += 1
                continue
                
            else:
                maxProduct = maxProduct * n
        if zeroCount > 1:
            return [0]*len(nums)
        if zeroCount:
            for n in nums:
                if n != 0:
                    output.append(0)
                else:
                    outputProduct=maxProduct
                    output.append(outputProduct)
        elif zeroCount == 0:
            for n in nums:
                outputProduct=maxProduct//n
                output.append(outputProduct)

        return output

        