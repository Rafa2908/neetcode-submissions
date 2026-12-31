class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram: dict[str, List[str]] = {}
        sortedArray = []
        anagrams = []

        for s in strs:
            sortedArray.append("".join(sorted(list(s))))

        for i, v in enumerate(sortedArray):
            if v in anagram:
                anagram.get(v).append(strs[i])
            else:
                word = []
                word.append(strs[i])
                anagram[v] = word
        
        for key, value in anagram.items():
            anagrams.append(value)

        return anagrams