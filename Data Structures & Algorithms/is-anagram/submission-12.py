class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_obj={};
        for char in s:
            if char in freq_obj:
                freq_obj[char]+=1
            else:
                freq_obj[char]=1
        
        for char in t:
            if char in freq_obj:
                freq_obj[char] -=1
            else:
                freq_obj[char]=1
                return False
            if freq_obj[char]==0:
                 freq_obj.pop(char,"None")
        if not freq_obj:
            return True
        else:
            return False
                 

        