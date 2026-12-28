class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen: dict[str, int] = {}

        for n in list(s):
            if n in seen:
                seen[n] = seen.get(n) + 1
            else:
                seen[n] = 1

        

        for w in list(t):
            if w in seen:
                seen[w] = seen.get(w)-1
            else:
                seen[w] = 1
        
        for key, value in seen.items():
            if value != 0:
                return False
        return True