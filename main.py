"""Report per line whether its brackets are balanced and properly nested.

Only the six characters ()[]{} count, wherever they stand. A line ends
at a line feed and nowhere else, so the text is split on "\\n" alone.
"""

import os
import re

OPENERS = {"(": ")", "[": "]", "{": "}"}
CLOSERS = {")": "(", "]": "[", "}": "{"}
BRACKET = re.compile(r"[()\[\]{}]")


def balanced(line: str) -> bool:
    stack = []
    for char in BRACKET.findall(line):
        if char in OPENERS:
            stack.append(char)
        elif not stack or stack.pop() != CLOSERS[char]:
            return False
    return not stack


def main() -> None:
    input_name = next(name for name in os.listdir("/input") if name.endswith(".in"))
    with open("/input/" + input_name, "rb") as handle:
        text = handle.read().decode("utf-8")
    lines = text.split("\n")
    lines.pop()  # the piece after the final line feed is not a line
    answer = "".join("true\n" if balanced(line) else "false\n" for line in lines)
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + input_name[:-3] + ".out", "w", encoding="utf-8") as handle:
        handle.write(answer)


if __name__ == "__main__":
    main()
