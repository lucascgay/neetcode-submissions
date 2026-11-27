class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    
        s_dict = {}
        t_dict = {}

        for letter in s:
            if s_dict.get(letter, 0):
                s_dict[letter] += 1
            else:
                s_dict[letter] = 1

        for letter in t:
            if t_dict.get(letter, 0):
                t_dict[letter] += 1
            else:
                t_dict[letter] = 1


        return t_dict == s_dict