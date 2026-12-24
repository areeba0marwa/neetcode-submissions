class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ctr1 = {}
        ctr2 = {}
        for char in s:
            ctr1[char] = ctr1.get(char,0)+1
        for letter in t:
            ctr2[letter] = ctr2.get(letter,0)+1
        # ctr1 = dict(sorted(ctr1.items())) --> dict dont need     sorting to compare
        # ctr2 = dict(sorted(ctr2.items()))
        return ctr1 == ctr2
