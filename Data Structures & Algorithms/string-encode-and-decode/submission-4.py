class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append('#')
            res.append(s)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        start = 0
        while start < len(s):
            end = start
            while s[end] != "#":
                end += 1
            
            wordlength = int(s[start:end])
            start = end + 1
            end = start + wordlength
            word = s[start:end]
            res.append(word)
            start = end
        
        return res