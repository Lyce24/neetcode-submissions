class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for word in strs:
            counts = [0] * 26

            for letter in word:
                counts[ord(letter) - ord("a")] += 1

            groups[tuple(counts)].append(word)

        return list(groups.values())

    def groupAnagrams_bf(self, strs: List[str]) -> List[List[str]]:
        # brute force first
        letter_dict = dict()
        return_list = []

        for i in range(len(strs)):
            letter_dict[i] = set(strs[i])

        seen_idx = set()

        for key, val in letter_dict.items():
            if key in seen_idx:
                continue
            temp_dict = letter_dict.copy()
            temp_dict.pop(key)
            temp_list = [strs[key]]

            seen_idx.add(key)

            for key_t, val_t in temp_dict.items():
                if val == val_t:
                    temp_list.append(strs[key_t])
                    seen_idx.add(key_t)

            return_list.append(temp_list)

        return return_list