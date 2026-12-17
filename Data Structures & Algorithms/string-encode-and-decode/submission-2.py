class Solution:

    def encode(self, strs: List[str]) -> str:
        encryption = ""
        for word in strs:
            encryption = encryption + word + "~"
            #"".join(encryption)
        return encryption


    def decode(self, s: str) -> List[str]:
        decryption = []
        temp = ""
        for i in s:
            if i != "~":
                temp = temp + i
            else:
                decryption.append(temp)
                temp = ""
        return decryption
