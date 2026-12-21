"""Sum the squares of the even integers on the input line.

The grader puts one test line in the only file under /input and reads
the answer from the matching file under /output. Integers may have up
to 1,000 digits, so parity is read from the last digit and only even
integers are converted with int() -- odd giants never pay for a big
conversion, and every square stays exact.

Repeated tokens are tallied first, so a value that appears many times
is converted and squared once and then multiplied by its count.
"""

import os
from collections import Counter


def solve(data: bytes) -> int:
    total = 0
    for token, count in Counter(data.split()).items():
        # Last byte is the last digit; '0' is 48, so an even digit has
        # an even byte value. This holds for negatives too.
        if token[-1] & 1 == 0:
            value = int(token)
            total += count * value * value
    return total


def main() -> None:
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as handle:
        data = handle.read()
    answer = str(solve(data)) + "\n"
    out_name = name.rsplit(".", 1)[0] + ".out" if "." in name else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + out_name, "w") as handle:
        handle.write(answer)


if __name__ == "__main__":
    main()
