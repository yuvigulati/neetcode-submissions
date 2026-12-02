class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = {}

        for word in strs:
            counts = [0] * 26

            for char in word:
                index = ord(char) - ord("a")
                counts[index] += 1

            key = tuple(counts)
            
            if key in anagram_map:
                anagram_map[key].append(word)
            else:
                anagram_map[key] = [word]

        return list(anagram_map.values())
