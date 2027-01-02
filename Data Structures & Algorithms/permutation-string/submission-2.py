class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        f1 = {}
        f2 = {}

        for i in range(len(s1)):
            f1[s1[i]] = f1.get(s1[i], 0) + 1

        for l in range(len(s2) - len(s1) + 1):
            r = l + len(s1) - 1

            if l == 0:
                for i in s2[l:r+1]:
                    f2[i] = f2.get(i, 0) + 1
            else:
                outgoing = s2[l-1]
                incoming = s2[r]

                f2[outgoing] -= 1
                if f2[outgoing] == 0:
                    del f2[outgoing]

                f2[incoming] = f2.get(incoming, 0) + 1

            if f1 == f2:
                return True

        return False