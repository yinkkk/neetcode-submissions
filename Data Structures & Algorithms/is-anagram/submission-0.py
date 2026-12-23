class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sd = dict()
        s_len = len(s)
        td = dict()
        t_len = len(t)
        if s_len != t_len: return False
        for i in range(s_len):
            sd[s[i]] = sd.get(s[i],0) + 1
            td[t[i]] = td.get(t[i],0) + 1
        return sd == td