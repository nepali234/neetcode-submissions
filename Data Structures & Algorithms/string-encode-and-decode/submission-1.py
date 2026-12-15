class Solution:

    def encode(self, strs: List[str]) -> str:
        
        res = ""
        for s in strs:
            l = len(s)
            res += str(l) + '#' + s
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        j = 0

        res = []

        while i < len(s):
            
            while j < len(s) and s[j] != '#':
                j += 1
            #end of number
            l = int(s[i: j])
            word = s[j + 1 : j + l + 1]
            res.append(word)
            j += l + 1
            i = j
        return res
        