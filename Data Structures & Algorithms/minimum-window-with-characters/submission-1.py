class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""

        t_counts = {}
        #map for t_counts
        for ch in t:
            t_counts[ch] = t_counts.get(ch, 0) + 1

        window_counts = {}
        have, need = 0, len(t_counts)
        min_left, min_right = 0, float("inf")
        left = 0

        for right in range(len(s)):
            ch = s[right]
            window_counts[ch] = window_counts.get(ch, 0) + 1

            # Increment 'have' only on the exact transition where ch meets its quota in t
            if ch in t_counts and window_counts[ch] == t_counts[ch]:
                have += 1

            # Shrink from left while the window satisfies every required character in t
            while have == need:
                if (right - left) < (min_right - min_left):
                    min_left, min_right = left, right

                left_ch = s[left]
                window_counts[left_ch] -= 1
                if left_ch in t_counts and window_counts[left_ch] < t_counts[left_ch]:
                    have -= 1
                left += 1

        return "" if min_right == float("inf") else s[min_left : min_right + 1]