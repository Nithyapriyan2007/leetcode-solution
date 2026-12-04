from functools import lru_cache


class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set = set(wordDict)
        if not word_set:
            return []

        n = len(s)
        max_len = max(len(w) for w in word_set)

        @lru_cache(None)
        def dfs(start: int) -> list[str]:
            if start == n:
                return [""]

            sentences: list[str] = []
            end_limit = min(n, start + max_len)

            for end in range(start + 1, end_limit + 1):
                word = s[start:end]
                if word in word_set:
                    for suffix in dfs(end):
                        if suffix:
                            sentences.append(f"{word} {suffix}")
                        else:
                            sentences.append(word)

            return sentences

        return dfs(0)