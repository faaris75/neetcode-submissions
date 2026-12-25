class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        l=0
        max_len = 0

        for r in range(len(s)):
            while s[r] in char_set:     #I used an if statement instead of while
                char_set.remove(s[l])   # I did char_set[s[r]]-=1 which is only for dictionary/hashmap and also i used r instead of l
                l+=1
            char_set.add(s[r])      #I used .append() which is only for lists
            max_len = max(max_len,r-l+1)
        return max_len


    


























'''class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        max_len = 0
        l = 0

        for r in range(len(s)):
            while s[r] in char_set:
                char_set.remove(s[l])       # I made a mistake here by incrementing the l before removing the s[l]
                l += 1
            char_set.add(s[r])
            max_len = max(max_len, r - l + 1)

        return max_len'''