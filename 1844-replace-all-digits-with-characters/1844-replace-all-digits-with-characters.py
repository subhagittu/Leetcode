class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        n = len(s)
        arr = list(s)
        for i in range(1, n, 2):
            arr[i] = chr(ord(arr[i - 1]) + int(arr[i]))
        return "".join(arr)