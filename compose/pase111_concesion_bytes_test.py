import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I strips script dir
from pase111_concesion_bytes import adjudicate

MIT = b"""MIT License

Copyright (c) 2026 Somebody

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
"""
# 110-A2's counterexample shape: grants MIT, never writes the bare word "MIT".
MIT_NO_NAME = MIT.replace(b"MIT License\n\n", b"")
APACHE = b"""Apache License
Version 2.0, January 2004
TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
"""
VERSE = b"roses are red\nviolets are blue\n"  # p1147's 34-byte non-grant

def main():
    fails = []
    def ck(label, got, want):
        if got != want:
            fails.append(f"{label}: got {got!r}, want {want!r}")

    ck("canonical MIT", adjudicate(MIT)["verdict"], "MIT")
    # The whole point of 110-A2: a real MIT grant with no bare "MIT" token.
    ck("MIT without the name", adjudicate(MIT_NO_NAME)["verdict"], "MIT")
    assert b"MIT" not in MIT_NO_NAME, "fixture must not contain the bare token"
    ck("Apache-2.0", adjudicate(APACHE)["verdict"], "Apache-2.0")
    # A verse is not a grant: must NOT be adjudicated as one.
    ck("34-byte verse", adjudicate(VERSE)["verdict"], "UNRESOLVED")
    # Digest must be over the file AS SERVED (p941: a trailing newline short = defect).
    ck("digest is newline-sensitive",
       adjudicate(MIT)["sha256_12"] == adjudicate(MIT.rstrip(b"\n"))["sha256_12"], False)

    if fails:
        print("FAIL"); [print("  -", f) for f in fails]; return 1
    print(f"PASS  ({5} assertions)"); return 0

sys.exit(main())
