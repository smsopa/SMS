import unittest

class TestAssembler(unittest.TestCase):

    def test_encoding(self):
        # Test valid instruction encoding
        self.assertEqual(encode_instruction('LOAD A, 5'), '0001 0100 0000 0101')
        self.assertEqual(encode_instruction('STORE A, 5'), '0010 0100 0000 0101')

        # Test invalid instruction encoding
        with self.assertRaises(ValueError):
            encode_instruction('INVALID A, 5')

    def test_decoding(self):
        # Test valid instruction decoding
        self.assertEqual(decode_instruction('0001 0100 0000 0101'), 'LOAD A, 5')
        self.assertEqual(decode_instruction('0010 0100 0000 0101'), 'STORE A, 5')

        # Test invalid instruction decoding
        with self.assertRaises(ValueError):
            decode_instruction('INVALID INSTRUCTION')

    def test_instruction_validation(self):
        # Test valid instructions
        self.assertTrue(validate_instruction('LOAD A, 5'))
        self.assertTrue(validate_instruction('STORE A, 5'))

        # Test invalid instructions
        self.assertFalse(validate_instruction('INVALID INSTRUCTION'))

    def test_edge_cases(self):
        # Test edge cases such as empty instructions
        with self.assertRaises(ValueError):
            encode_instruction('')
        with self.assertRaises(ValueError):
            decode_instruction('')

        # Test maximum input size
        max_input = 'LOAD A, ' + ', '.join([str(i) for i in range(256)])
        self.assertEqual(encode_instruction(max_input), expected_output)

    def test_full_assembly_program(self):
        # Test a complete assembly program
        program = [
            'LOAD A, 5',
            'STORE A, 0',
            'LOAD B, 10',
            'ADD A, B',
            'STORE A, 1'
        ]
        expected_output = '...'  # Replace with expected binary output
        self.assertEqual(assemble_program(program), expected_output)

if __name__ == '__main__':
    unittest.main()