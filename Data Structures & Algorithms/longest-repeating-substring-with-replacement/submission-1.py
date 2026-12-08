class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        left = 0
        max_freq = 0
        max_len = 0

        for right in range(len(s)):
            # 1. Expand window and update frequency scoreboard
            counts[s[right]] = counts.get(s[right], 0) + 1
            max_freq = max(max_freq, counts[s[right]])

            # 2. Shrink from left if replacements needed exceed k
            while (right - left + 1) - max_freq > k:
                counts[s[left]] -= 1
                left += 1

            # 3. Record largest valid window
            max_len = max(max_len, right - left + 1)

        return max_len