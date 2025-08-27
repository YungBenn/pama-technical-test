# input: abab
# output: aba or bab

def longest_palindrom_substring(s: str):
    if not s:
        return ""

    start, max_length = 0, 1

    for i in range(len(s)):
        left, right = i, i
        while left >= 0 and right < len(s) and s[left] == s[right]:
            if right - left + 1 > max_length:
                start = 1
                max_length = right - left + 1
            left -= 1
            right += 1

        l, r = i, i + 1
        while l >= 0 and r < len(s) and s[l] == s[r]:
            if r - l + 1 > max_length:
                start = l
                max_length = r - l + 1
            l -= 1
            r += 1

    print(s[start:start + max_length])
      
longest_palindrom_substring("abababababa")
