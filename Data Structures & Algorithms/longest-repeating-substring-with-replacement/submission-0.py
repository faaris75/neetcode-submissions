class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_freq = 0
        res = 0

        for right in range(len(s)):
            c = s[right]
            count[c] = count.get(c, 0) + 1
            max_freq = max(max_freq, count[c])

            while (right - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1

            res = max(res, right - left + 1)

        return res


















'''class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hashmap = {}
        for i, c in enumerate(s):
            if i+1 <len(s) and s[i]==s[i+1] in hashmap:
                hashmap[c]=i+1
            else:
                hashmap[c]= 1
        topvalues = sorted(hashmap,key=hashmap.get, reverse = True)

        topvalueslist = []
        topvalueslist.append(topvalues)

        for i ,s in enumerate(topvalueslist):
            if k in topvalueslist:
                maxtotal = 0
                max1 = topvalueslist[i-1]
                max2 = topvalueslist[i+1]
                maxtotal = max(max1,max2)
                return maxtotal
            return 0'''





            
            


        