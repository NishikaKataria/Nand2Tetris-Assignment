import sys
from pathlib import Path

# Predefined symbols
symbols = {
    "SP": 0,
    "LCL": 1,
    "ARG": 2,
    "THIS": 3,
    "THAT": 4,
    "SCREEN": 16384,
    "KBD": 24576
}

for i in range(16):
    symbols["R" + str(i)] = i

# Read assembly file
def read_file(filename):
    instructions = []

    with open(filename, "r") as file:
        for line in file:
            line = line.split("//")[0].strip()

            if line:
                instructions.append("".join(line.split()))

    return instructions

# First pass: Find labels
def first_pass(instructions):
    rom_address = 0
    program = []

    for line in instructions:
        if line.startswith("("):
            label = line[1:-1]
            symbols[label] = rom_address
        else:
            program.append(line)
            rom_address += 1

    return program
# C-instruction computation codes
comp = {
    "0": "0101010",
    "1": "0111111",
    "-1": "0111010",
    "D": "0001100",
    "A": "0110000",
    "M": "1110000",
    "!D": "0001101",
    "!A": "0110001",
    "!M": "1110001",
    "-D": "0001111",
    "-A": "0110011",
    "-M": "1110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "M+1": "1110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "M-1": "1110010",
    "D+A": "0000010",
    "D+M": "1000010",
    "D-A": "0010011",
    "D-M": "1010011",
    "A-D": "0000111",
    "M-D": "1000111",
    "D&A": "0000000",
    "D&M": "1000000",
    "D|A": "0010101",
    "D|M": "1010101"
}

dest = {
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "A": "100",
    "AM": "101",
    "AD": "110",
    "AMD": "111"
}

jump = {
    "": "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111"
}

# Second pass: Convert instructions to binary
def second_pass(program):
    binary = []
    ram_address = 16

    for line in program:

        # A-instruction
        if line.startswith("@"):
            value = line[1:]

            if value.isdigit():
                address = int(value)
            else:
                if value not in symbols:
                    symbols[value] = ram_address
                    ram_address += 1

                address = symbols[value]

            if not 0 <= address <= 32767:
                raise ValueError("Invalid A-instruction address")

            binary.append(format(address, "016b"))

        # C-instruction
        else:
            d = ""
            j = ""
            c = line

            if "=" in c:
                d, c = c.split("=")

            if ";" in c:
                c, j = c.split(";")

            instruction = "111" + comp[c] + dest[d] + jump[j]
            binary.append(instruction)

    return binary

# Main function
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 assembler.py filename.asm")
        return

    filename = Path(sys.argv[1])

    instructions = read_file(filename)
    program = first_pass(instructions)
    binary = second_pass(program)

    output_file = filename.with_suffix(".hack")

    with open(output_file, "w") as file:
        for instruction in binary:
            file.write(instruction + "\n")

    # Extra feature for K = 57
    symbols_file = filename.parent / "symbols.txt"

    with open(symbols_file, "w") as file:
        for name, address in symbols.items():
            file.write(f"{name} = {address}\n")

    print("Assembly successful!")
    print("Machine code saved:", output_file)
    print("Symbols saved:", symbols_file)

if __name__ == "__main__":
    main()