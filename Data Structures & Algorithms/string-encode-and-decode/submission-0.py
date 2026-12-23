class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        res = []
        idx = 0 
        while (idx < len(s)):
            j = s.find("#", idx)
            length = int(s[idx:j])
            start = j+1
            end = start + length
            res.append(s[start:end])
            idx = end
        return res


