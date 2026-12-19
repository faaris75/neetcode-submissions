class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        count_s1 = [0] * 26
        count_s2 = [0] * 26

        # Initialize the first window
        for i in range(n1):
            count_s1[ord(s1[i]) - 97] += 1
            count_s2[ord(s2[i]) - 97] += 1

        if count_s1 == count_s2:
            return True

        # Slide the window of size n1 across s2
        for i in range(n1, n2):
            count_s2[ord(s2[i]) - 97] += 1          # add incoming char
            count_s2[ord(s2[i - n1]) - 97] -= 1     # remove outgoing char

            if count_s1 == count_s2:
                return True

        return False





'''class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        sorted(s1)
        sorted(s2)
        hashmap = {}
        for i in range(len(s1)):
            hashmap[s1[i]] = i
            for n in range(len(s2)):
                if s2[n] in hashmap:
                    return True
        return False'''

        