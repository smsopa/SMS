# Assembler for 16-bit Instruction Encoding

class Assembler:
    # Define instruction set
    INSTRUCTION_SET = {
        'LOAD': 0b0001,
        'STORE': 0b0010,
        'ADD': 0b0011,
        'SUB': 0b0100,
        'JMP': 0b0101,
        'NOP': 0b1111
    }

    def __init__(self):
        self.instructions = []

    # Parse assembly instructions
    def parse(self, assembly_code):
        lines = assembly_code.split('\n')
        for line in lines:
            stripped = line.strip()
            if stripped and stripped[0] != '#':  # Ignore comments
                self.instructions.append(stripped)

    # Encode instructions into 16-bit representation
    def encode(self):
        encoded = []
        for instruction in self.instructions:
            parts = instruction.split()
            opcode = self.INSTRUCTION_SET.get(parts[0])
            operands = parts[1:] if len(parts) > 1 else []
            if opcode is not None:
                # For simplified encoding, append operand bits as is
                encoded_instruction = (opcode << 12) | sum(int(o) for o in operands)  # Example logic
                encoded.append(encoded_instruction)
            else:
                raise ValueError(f'Unknown instruction: {parts[0]}')
        return encoded

# Example usage:
if __name__ == '__main__':
    assembler = Assembler()
    code = '''
    LOAD 2
    ADD 3
    STORE 5
    '''
    assembler.parse(code)
    instructions = assembler.encode()
    print(instructions)  # List of 16-bit encoded instructions
