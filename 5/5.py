class Solution(object):
    def longestPalindrome(self, s):
        res = s[::-1]
        max = ""
        for i in range(len(s)):
            for j in range(i+1, len(s)+1):
                if s[i:j] == res[len(s)-j:len(s)-i] and len(s[i:j]) > len(max):
                    max = s[i:j]
        return max