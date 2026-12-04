class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        missing = (not has_lower) + (not has_upper) + (not has_digit)

        # Collect lengths of all runs of 3 or more repeating characters
        repeats = []
        i = 0
        while i < n:
            j = i
            while j < n and password[j] == password[i]:
                j += 1
            length = j - i
            if length >= 3:
                repeats.append(length)
            i = j

        if n < 6:
            return max(6 - n, missing)

        if n <= 20:
            replacements = sum(length // 3 for length in repeats)
            return max(replacements, missing)

        # n > 20: deletions are required
        deletions = n - 20
        rem_deletions = deletions

        # 1. Use 1 deletion on runs with length % 3 == 0 to save 1 replacement each
        for idx in range(len(repeats)):
            if rem_deletions < 1:
                break
            if repeats[idx] >= 3 and repeats[idx] % 3 == 0:
                repeats[idx] -= 1
                rem_deletions -= 1

        # 2. Use 2 deletions on runs with length % 3 == 1 to save 1 replacement each
        for idx in range(len(repeats)):
            if rem_deletions < 2:
                break
            if repeats[idx] >= 4 and repeats[idx] % 3 == 1:
                repeats[idx] -= 2
                rem_deletions -= 2

        # 3. Use remaining deletions on any remaining runs of length >= 3
        for idx in range(len(repeats)):
            if rem_deletions <= 0:
                break
            if repeats[idx] >= 3:
                use = min(rem_deletions, repeats[idx] - 2)
                repeats[idx] -= use
                rem_deletions -= use

        replacements = sum(length // 3 for length in repeats)
        return deletions + max(replacements, missing)