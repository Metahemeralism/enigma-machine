# enigma.py - Main entry point for the Enigma machine project
class EnigmaMachine:
    def __init__(self, wiring):
        self.wiring = wiring
        self.position = 0

    def letter_to_number(self, letter):
        return ord(letter.upper()) - ord('A')

    def number_to_letter(self, number):
        if number not in range(0,26):
            raise ValueError('Number must be in range (0, 25)')
        else:
            return chr(number + ord('A'))
        
    def encode_forward(self, letter):
        position = self.letter_to_number(letter)
        output_letter = self.wiring[position]
        return output_letter
        
if __name__ == "__main__":
    rotor = EnigmaMachine('EKMFLGDQVZNTOWYHXUSPAIBRCJ')
    result = rotor.encode_forward('A')
    print(f"A -> {result}")