class Solution:

    def encode(self, strs: List[str]) -> str:
        arr = []
        for word in strs:
            arr.append(str(len(word)) + "#" + word)
        return " ".join(arr)
            

    def decode(self, s: str) -> List[str]:
        decode =  []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j = j +1
            length = int(s[i:j])
            word = s[j+1:j+1+length]
            decode.append(word)
            i = j + 1 + length

        return decode 




