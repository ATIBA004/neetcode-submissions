class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return "empty"
        if strs == [""]:
            return ""

        encryption = '--'.join(strs)
        return encryption
        
            

    def decode(self, s: str) -> List[str]:
        if s == "empty":
            return []

        origin = s.split('--')
        return origin
        
            
