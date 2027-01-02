class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        seen = False
        for digit1 in "9876543210":
            if digit1 in s:
                if seen == True:
                    return int(digit1)
                seen = True

        return -1
