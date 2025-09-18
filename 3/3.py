class Solution(object):
    def lengthOfLongestSubstring(self, s):
        x = []
        max = 0
        for i in s:
            if i not in x:
                x.append(i)
            else:
                if len(x) > max:
                    max = len(x)
                for j in x:
                    if j == i:
                        for n in range(x.index(j)+1):
                            del x[0]
                x.append(i)
            if len(x) > max:
                max = len(x)
        return max