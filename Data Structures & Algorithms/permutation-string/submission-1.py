class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        len1, len2 = len(s1), len(s2)
        if len1 > len2:
            return False

        s1_count = [0] * 26
        win_count = [0] * 26

        for i in range(len1):
            s1_count[ord(s1[i]) - ord('a')] += 1
            win_count[ord(s2[i]) - ord('a')] += 1

        if s1_count == win_count:
            return True

        for right in range(len1, len2):
            # Add incoming character on the right
            win_count[ord(s2[right]) - ord('a')] += 1
            # Remove outgoing character on the left
            left_char = s2[right - len1]
            win_count[ord(left_char) - ord('a')] -= 1

            if s1_count == win_count:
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

        