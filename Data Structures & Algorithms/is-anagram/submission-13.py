class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # freq_obj={};
        # for char in s:
        #     if char in freq_obj:
        #         freq_obj[char]+=1
        #     else:
        #         freq_obj[char]=1
        
        # for char in t:
        #     if char in freq_obj:
        #         freq_obj[char] -=1
        #     else:
        #         freq_obj[char]=1
        #         return False
        #     if freq_obj[char]==0:
        #          freq_obj.pop(char,"None")
        # if not freq_obj:
        #     return True
        # else:
        #     return False
         if len(s) != len(t):
            return False
         hash_s={}
         hash_t={}
         for i in range (len(s)):
            hash_s[s[i]]=hash_s.get(s[i],0)+1
            hash_t[t[i]]=hash_t.get(t[i],0)+1
         return hash_s == hash_t

       
        