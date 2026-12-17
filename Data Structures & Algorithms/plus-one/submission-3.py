class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        ind_digit = len(digits) - 1
        while ind_digit > -1:
            if digits[ind_digit] == 9:
                digits[ind_digit] = 0
                ind_digit -= 1
            else:
                digits[ind_digit] += 1
                break       
        
        return [1] + digits if ind_digit == -1 else digits