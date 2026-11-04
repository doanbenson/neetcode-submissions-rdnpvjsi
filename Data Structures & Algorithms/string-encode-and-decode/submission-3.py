class Solution:

    def encode(self, strs: List[str]) -> str:
        # 4#1str 3#str
        res = []
        for s in strs:
            res.append(str(len(s)) + "#" + s)
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res = []

        found_delimiter = False
        len_str = []

        c = 0
        while c < len(s):
            if s[c] == "#" and not found_delimiter:
                found_delimiter = True
                c += 1
            elif s[c].isnumeric() and not found_delimiter:
                len_str.append(s[c])
                c += 1
            if found_delimiter:
                total_len = ''.join(len_str)
                end = c + int(total_len)
                res.append(s[c:end])
                c = end

                found_delimiter = False
                len_str = []
        
        return res

                
            #res.append(s[beginning:beginning + count])