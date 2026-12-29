from collections import defaultdict

def groupAnagrams(strs: list[str]) -> list[list[str]]:
  groups = defaultdict(list)
  for word in strs:
    count = [0] * 26
    for ch in word:
      index = ord(ch) - ord("a")
      count[index] += 1
    groups[tuple(count)].append(word)
  return list(groups.values())

words = ["eat", "tea", "tan", "ate", "nat", "bat"]
result = groupAnagrams(words)
print(result)
