class Solution:

    def encode(self, strs: List[str]) -> str:
        a=""
        for i in strs:
            a+=str(len(i))+"#"+i
        return a

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i

            # Find the #
            while s[j] != '#':
                j += 1

            # Get the length
            l = int(s[i:j])

            # Extract the string
            res.append(s[j+1:j+1+l])

            # Move i to the start of the next encoded string
            i = j + 1 + l

        return res