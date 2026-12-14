class Solution:
    def isValid(self, s: str) -> bool:
        reg = []
        par = {
            ")":"(",
            "]":"[",
            "}":"{"
        }

        for p in s:
            if p in par:
                if reg and reg[-1] == par[p]:
                    reg.pop()
                else:
                    return False
            else:
                reg.append(p)
        
        if reg:
            return False
        else:
            return True