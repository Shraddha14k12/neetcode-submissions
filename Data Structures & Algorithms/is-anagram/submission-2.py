class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_dic, t_dic = {}, {}

        for char in s: 
            if char in s_dic :
                s_dic[char] += 1
            else: 
                s_dic[char] = 1

        for ch in t:
            if ch in t_dic :
                t_dic[ch] += 1
            else: 
                t_dic[ch] = 1
        
        return s_dic == t_dic