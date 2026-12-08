class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_counts = {}
        for ch in s1:
            s1_counts[ch] = s1_counts.get(ch, 0) + 1

        window_counts = {}
        left = 0

        for right in range(len(s2)):
            ch = s2[right]
            window_counts[ch] = window_counts.get(ch, 0) + 1

            # Shrink from left whenever any character exceeds its allowed quota in s1
            while window_counts[ch] > s1_counts.get(ch, 0):
                left_ch = s2[left]
                window_counts[left_ch] -= 1
                left += 1

            # Since no character exceeds its quota, length == len(s1) guarantees an exact match
            if right - left + 1 == len(s1):
                return True

        return False