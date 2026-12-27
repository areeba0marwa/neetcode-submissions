class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # min_word = min(strs, key = len)
        # prefix =''
        # flag = True
        # for i in range(len(min_word)):
        #     j=0
        #     while j< (len(strs)-1):
        #         if not strs[j][i] == strs[j+1][i]:
        #             flag = False
        #             break
        #         else:
        #             j+=1
        #     if flag:
        #         prefix = prefix+strs[j][i]
        # return prefix

    # another approach
        prefix = min(strs,key = len)
        for word in strs:
            while not word.startswith(prefix):
                prefix = prefix[:-1]
        return prefix
