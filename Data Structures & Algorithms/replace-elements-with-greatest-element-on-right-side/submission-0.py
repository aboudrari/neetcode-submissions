class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        result = []
        for i in range(len(arr) - 1):
            new_arr = arr[i + 1 :]
            max_ = max(new_arr)
            result.append(max_)
        result.append(-1)
        return result        