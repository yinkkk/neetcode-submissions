class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        def getTuple(s: str):
            sd = dict()
            s_len = len(s)
            for i in range(s_len):
                sd[s[i]] = sd.get(s[i],0) + 1
            sd = tuple(sorted(sd.items()))
            return sd

        ans = []
        str_idx = 0
        str_dict = dict()
        for str in strs:
        # 给每个str收集数据，写为dict，然后转为一个 tuple
            str_tuple = getTuple(str)
        # 根据 tuple 做 key ，做一个字典映射 ， tuple -> int
            if str_tuple in str_dict:
                strr_idx = str_dict[str_tuple]
                ans[strr_idx].append(str)
            # 查到的话,就append  str到对应 idx list的最后面
            else:
                strr_idx = str_idx
                str_idx += 1 
                str_dict[str_tuple] = strr_idx
                ans.append([])
                ans[strr_idx].append(str)
        return ans
            # 查找不到的话 ，就新立一个idx ,并且给ans append一个list

        