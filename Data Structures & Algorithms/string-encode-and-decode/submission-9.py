class Solution:
    def encode(self, strs: List[str]) -> str:
        # prefix the count so [] and [""] are distinguishable
        count = len(strs)
        if count == 0:
            return "0#"
        sts_new = []
        for s in strs:
            sts_new.append("".join(chr(ord(c)*7) for c in s))
        return f"{count}#" + "*99*".join(sts_new)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []   # encoded empty list is "0#" so this is mostly defensive
        cnt_str, rest = s.split("#", 1)
        cnt = int(cnt_str)
        if cnt == 0:
            return []
        # special-case: count==1 and rest=="" means [""] (single empty string)
        if cnt == 1 and rest == "":
            return [""]
        parts = rest.split("*99*")
        res = []
        for part in parts:
            res.append("".join(chr(ord(c)//7) for c in part))
        return res
