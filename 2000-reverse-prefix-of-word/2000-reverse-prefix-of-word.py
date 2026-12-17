class Solution(object):
    def reversePrefix(self, word, ch):
        if ch not in word:
            return word
        stack = []
        i = 0
        while i < len(word):
            stack.append(word[i])
            i += 1
            if word[i-1] == ch:
                break
        result = ""
        while stack:
            result += stack.pop()
        return result + word[i:]
