import hashlib, re, sys

# Adjudicate a licence grant from its OWN BYTES.
# Deliberately NOT `grep MIT` (collides with the substring inside MIT's canonical
# text, 110-L1) and NOT `grep -w MIT` (false-red on crewAIInc/crewAI, 110-A2).
# Discriminates on OPERATIVE text only.
OPERATIVE = [
    ("Apache-2.0", [r"Apache License", r"Version 2\.0",
                    r"TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION"]),
    ("AGPL-3.0",   [r"GNU AFFERO GENERAL PUBLIC LICENSE"]),
    ("GPL-3.0",    [r"GNU GENERAL PUBLIC LICENSE", r"Version 3"]),
    ("GPL-2.0",    [r"GNU GENERAL PUBLIC LICENSE", r"Version 2"]),
    ("LGPL-3.0",   [r"GNU LESSER GENERAL PUBLIC LICENSE"]),
    ("MPL-2.0",    [r"Mozilla Public License Version 2\.0"]),
    ("BSD-3",      [r"Redistribution and use in source and binary forms",
                    r"name of the copyright holder"]),
    ("BSD-2",      [r"Redistribution and use in source and binary forms"]),
    ("MIT",        [r"Permission is hereby granted, free of charge"]),
]
RESTRICTIVE = [r"[Nn]on-?[Cc]ommercial", r"NonCommercial", r"not permitted",
               r"all rights reserved", r"Enterprise Edition", r"commercial license"]

def adjudicate(b: bytes):
    t = b.decode("utf-8", "replace")
    verdict = "UNRESOLVED"
    for name, pats in OPERATIVE:
        if all(re.search(p, t) for p in pats):
            verdict = name
            break
    flags = sorted({p for p in RESTRICTIVE if re.search(p, t)})
    return {
        "verdict": verdict,
        "bytes": len(b),
        "sha256_12": hashlib.sha256(b).hexdigest()[:12],
        "restrictive_hits": flags,
        "lines": t.count("\n"),
    }

if __name__ == "__main__":
    b = open(sys.argv[1], "rb").read()
    r = adjudicate(b)
    print(f"{r['verdict']}\t{r['bytes']} B\tsha256-12 {r['sha256_12']}\tlines {r['lines']}\tflags {r['restrictive_hits']}")
