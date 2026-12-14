class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        res = []
        s2hash = defaultdict(int)
        s1hash = defaultdict(int)

        have, need = 0, 0
        l = 0

        for ch in s1:
            s1hash[ch] += 1

        need = len(s1hash)

        for r in range(len(s2)):
            ch = s2[r]
            s2hash[ch] += 1

            if ch in s1hash and s2hash[ch] == s1hash[ch]:
                have += 1

            if r - l + 1 > len(s1):
                left = s2[l]

                if left in s1hash and s2hash[left] == s1hash[left]:
                    have -= 1

                s2hash[left] -= 1
                l += 1

            if have == need and r - l + 1 == len(s1):
                return True

        return False