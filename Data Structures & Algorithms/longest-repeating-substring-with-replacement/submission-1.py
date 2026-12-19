class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        l = 0
        counts = [0]*26
        for r in range(len(s)):
            counts[ord(s[r])-65]+=1            # I wrote ord(r) instead or ord(s[r])
            while((r-l+1)-max(counts))>k:     # I wrote while(r-l+1)>k
                counts[ord(s[l])-65]-=1
                l+=1
            longest = max(r-l+1,longest)
        return longest

       



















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





            
            


        