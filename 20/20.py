class Solution:
    def isValid(self, s: str) -> bool:
        current = []

        for i in s:
            if i == ")":
                try:
                    n = current.pop(0)
                except:
                    return False
                if n == "(":
                    continue
                else:
                    return False
            if i == "(":
                current.insert(0, i)
    
            if i == "]":
                try:
                    n = current.pop(0)
                except:
                    return False
                if n == "[":
                    continue
                else:
                    return False
            if i == "[":
                current.insert(0, i)
    
            if i == "}":
                try:
                    n = current.pop(0)
                except:
                    return False
                if n == "{":
                    continue
                else:
                    return False
            if i == "{":
                current.insert(0, i)
        if current != []:
            return False
        return True