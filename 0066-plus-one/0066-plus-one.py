class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        if digits[-1] != 9:
            digits[-1] += 1
            return digits
        
        remain = 1
        i = len(digits)-1
        while i>= 0:     
            sum = digits[i]+ 1
            if(sum%10 != 0):
                digits[i] = sum
                return digits
            else:
                digits[i] = 0
            i-= 1
        digits.insert(0 , 1)
        return digits

