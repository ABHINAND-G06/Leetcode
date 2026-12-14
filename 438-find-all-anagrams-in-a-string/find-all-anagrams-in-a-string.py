class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        res = []
        shash = defaultdict(int)
        phash = defaultdict(int)

        have, need = 0, 0
        l = 0

        for ch in p:
            phash[ch] += 1

        need = len(phash)

        for r in range(len(s)):
            ch = s[r]
            shash[ch] += 1

            if ch in phash and shash[ch] == phash[ch]:
                have += 1

            if r - l + 1 > len(p):
                left = s[l]

                if left in phash and shash[left] == phash[left]:
                    have -= 1

                shash[left] -= 1
                l += 1

            if have == need and r - l + 1 == len(p):
                res.append(l)

        return res