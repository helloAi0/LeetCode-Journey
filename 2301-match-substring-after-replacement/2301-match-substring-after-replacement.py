
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = {}

        for old, new in mappings:
            if old not in allowed:
                allowed[old] = set()
            allowed[old].add(new)

        m = len(sub)
        n = len(s)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if s[i + j] not in allowed.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False
