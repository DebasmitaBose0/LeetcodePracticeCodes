class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)
        for i in range(1, len(chars), 2):
            prev_char = chars[i - 1]
            shift_val = int(chars[i])
            chars[i] = chr(ord(prev_char) + shift_val)
        return "".join(chars)