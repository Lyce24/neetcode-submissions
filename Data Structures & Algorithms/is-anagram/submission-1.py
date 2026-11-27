class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter_s = [0]*26
        counter_t = [0]*26

        for letter in s:
            counter_s[(ord(letter) - ord("a"))] += 1
        
        for letter in t:
            counter_t[(ord(letter) - ord("a"))] += 1

        if tuple(counter_s) == tuple(counter_t):
            return True

        return False