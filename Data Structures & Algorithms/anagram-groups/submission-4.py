import collections
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic= {}
        for word in strs:
            signature = tuple(sorted(Counter(word).items()))
            if signature not in dic:
                dic[signature] = []
            dic[signature].append(word)
        
        # result =[]
        # for sig in dic:
        #     result.append(dic[sig])
        return list(dic.values())

