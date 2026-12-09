class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        left = 0

        while left + k < len(arr):
            if abs(arr[left] - x) > abs(arr[left + k] - x):
                left += 1
            elif arr[left] == arr[left + k]:
                left += 1
            else:
                break

        return arr[left : left + k]