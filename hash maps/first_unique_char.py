s = "leetcode"
count = {}

for ch in s:
    if ch in count:
        count[ch] += 1
    else:
        count[ch] = 1

for i in range(len(s)):
    if count[s[i]] == 1:
        print(i)
        break
else:
    print(-1)