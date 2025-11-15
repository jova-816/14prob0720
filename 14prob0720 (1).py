import enum
from typing import Dict


class Table:
    class States(enum.IntEnum):
        A = 0
        B = 1
        C = 2

    class Kind(enum.IntEnum):
        Letter = 0
        Digit = 1
        Other = 2   # <--- new kind

    # transition table: State × Kind -> State
    transitions: Dict[States, Dict[Kind, States]] = {
        States.A: {
            Kind.Letter: States.B,  # first letter -> accept state
            Kind.Digit: States.C,   # first digit -> reject state
            Kind.Other: States.C,   # anything else -> reject state
        },
        States.B: {
            Kind.Letter: States.B,  # stay accepting on letters
            Kind.Digit: States.B,   # stay accepting on digits
            Kind.Other: States.B,   # other symbols ALSO allowed after first letter
        },
        States.C: {
            Kind.Letter: States.C,  # once rejected, stay rejected
            Kind.Digit: States.C,
            Kind.Other: States.C,
        },
    }

    def parse(self, text: str) -> bool:
        state = Table.States.A
        for ch in text:
            if ch.isalpha():
                kind = Table.Kind.Letter
            elif ch.isdigit():
                kind = Table.Kind.Digit
            else:
                kind = Table.Kind.Other
            state = Table.transitions[state][kind]
        return state == Table.States.B



class Direct:
    class States(enum.Enum):
        I = 0
        F = 1
        M = 2
        STOP = 3

    def parse(self, text: str):
        text = text + "\n"
        state = Direct.States.I
        valid, magnitude, sign = True, 0, +1

        while state != Direct.States.STOP and valid:
            ch, text = text[0], text[1:] if len(text) > 1 else ""
            match state:
                case Direct.States.I:
                    if ch == "+":
                        sign, state = 1, Direct.States.F
                    elif ch == "-":
                        sign, state = -1, Direct.States.F
                    elif ch.isdigit():
                        magnitude, state = int(ch), Direct.States.M
                    else:
                        valid = False

                case Direct.States.F:
                    if ch.isdigit():
                        magnitude, state = int(ch), Direct.States.M
                    else:
                        valid = False

                case Direct.States.M:
                    if ch.isdigit():
                        magnitude = 10 * magnitude + int(ch)
                    elif ch == "\n":
                        state = Direct.States.STOP
                    else:
                        valid = False

        return valid, sign * magnitude if valid else None


class HexDirect:
    def parse(self, text: str):
        return False, None

def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--text", required=True)
    args = parser.parse_args()

    table = Table()
    # print True / False depending on whether the string is accepted
    print(table.parse(args.text))


if __name__ == "__main__":
    main()
