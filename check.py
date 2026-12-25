#!/usr/bin/env python3
"""Checks reviews.txt, bridged.txt, removed.txt and pubkeys.txt. With --fix, sorts the first three and writes pubkeys.txt."""

import re
import sys
from pathlib import Path

REVIEWS = Path(__file__).with_name("reviews.txt")
BRIDGED = Path(__file__).with_name("bridged.txt")
REMOVED = Path(__file__).with_name("removed.txt")
PUBKEYS = Path(__file__).with_name("pubkeys.txt")

KEY = r"[0-9a-f]{64}"
ADDRESS = r"((?:naddr|nevent)1[02-9ac-hj-np-z]+)"
REVIEW = re.compile(rf"{KEY} [a-z]+: \S.* {ADDRESS}")
REMOVAL = re.compile(
    rf"{KEY} (?:(?:spam|scam|nsfw|harassment|compromised|opt-out): \S.* {ADDRESS}"
    r"|illegal: (?!.*(?:naddr|nevent|note)1)\S.*)"
)

BECH32 = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"
GENERATORS = (0x3B6A57B2, 0x26508E6D, 0x1EA119FA, 0x3D4233DD, 0x2A1462B3)
NIP19_AUTHOR = 2


def decode(address):
    """The bytes of a NIP-19 address, or nothing if its checksum is wrong."""
    prefix, data = address.split("1")
    values = [BECH32.index(char) for char in data]
    checksum = 1
    for value in [*(ord(c) >> 5 for c in prefix), 0, *(ord(c) & 31 for c in prefix), *values]:
        top = checksum >> 25
        checksum = (checksum & 0x1FFFFFF) << 5 ^ value
        for bit, generator in enumerate(GENERATORS):
            if top >> bit & 1:
                checksum ^= generator
    if checksum != 1:
        return b""
    number = 0
    for value in values[:-6]:
        number = number << 5 | value
    bits = 5 * len(values[:-6])
    return (number >> bits % 8).to_bytes(bits // 8, "big")


def authors(address):
    data = decode(address)
    found = []
    while len(data) > 1:
        end = 2 + data[1]
        if data[0] == NIP19_AUTHOR:
            found.append(data[2:end].hex())
        data = data[end:]
    return found


def read(path, pattern, expected, errors):
    lines = path.read_text(encoding="utf-8").split("\n")
    seen = {}
    for number, line in enumerate(lines, 1):
        if not line:
            continue
        key = line[:64]
        match = pattern.fullmatch(line)
        if not match:
            errors.append(f"{path.name}:{number}: expected {expected}")
        elif match[1] and authors(match[1]) != [key]:
            errors.append(f"{path.name}:{number}: the address is mistyped, or does not name {key} as its author")
        elif seen.setdefault(key, line) != line:
            errors.append(f"{path.name}:{number}: {key} is already in this file")
    return sorted(set(lines) - {""})


fix = "--fix" in sys.argv[1:]
errors = []
reviews, bridged = (
    read(path, REVIEW, "'<hex key> reviewed: <why> <naddr or nevent>'", errors) for path in (REVIEWS, BRIDGED)
)
removed = read(
    REMOVED,
    REMOVAL,
    "'<hex key> <spam, scam, nsfw, harassment, compromised or opt-out>: <what happened> <naddr or nevent>'"
    " or '<hex key> illegal: <what happened, without any address>'",
    errors,
)
keys = [line[:64] for line in reviews]
bridged_keys = {line[:64] for line in bridged}
removed_keys = {line[:64] for line in removed}
for path, found in ((REVIEWS, set(keys)), (BRIDGED, bridged_keys)):
    for key in sorted(found & removed_keys):
        errors.append(f"{path.name}: {key} was taken off the list, see removed.txt")
for key in sorted(set(keys) & bridged_keys):
    errors.append(f"reviews.txt: {key} is also in bridged.txt, keep only one")

if not errors:
    for path, lines in ((REVIEWS, reviews), (BRIDGED, bridged), (REMOVED, removed), (PUBKEYS, keys)):
        text = "".join(line + "\n" for line in lines)
        if path.read_text(encoding="utf-8") == text:
            continue
        if fix:
            path.write_text(text, encoding="utf-8")
        else:
            errors.append(f"{path.name}: not up to date, run check.py --fix")
elif fix:
    errors.append("nothing was written")

print("\n".join(errors) or f"{len(reviews)} keys, {len(bridged)} bridged, no error")
sys.exit(bool(errors))
