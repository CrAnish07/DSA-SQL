class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        st = list(s)
        i = 0
        j = k-1

        while i < j:
            st[i], st[j] = st[j], st[i]
            i += 1
            j -= 1

        return "".join(st)
