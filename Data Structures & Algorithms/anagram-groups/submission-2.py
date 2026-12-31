class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = {}
        for s in strs:
            arr = [0] * 26

            for c in s:
                arr[ord(c) - ord("a")] +=1

            if tuple(arr) not in ans:
                ans[tuple(arr)] = []

            ans[tuple(arr)].append(s)
            
        return list(ans.values())