class Rotor:
    def __init__(self, name, wiring, notch):
        self.name = name
        self.wiring = wiring # Historical wiring configuration
        self.notch = notch # Historical notch position
        self.ring_setting = 0 # Initial ring setting
        self.position = 0

    def letter_to_number(self, letter):
        return ord(letter.upper()) - ord('A') # Convert letter to number (0-25)

    def number_to_letter(self, number):
        # Convert number to letter (0-25)
        if number not in range(0,26):
            raise ValueError('Number must be in range (0, 25)')
        else:
            return chr(number + ord('A')) 

    def encode_forward(self, letter, offset): # Encode letter forward through the rotor
        position = self.letter_to_number(letter)
        output_letter = self.wiring[(position + offset) % 26]
        
        return output_letter

    def encode_backward(self, letter, offset): # Encode letter backward through the rotor
        position = self.letter_to_number(letter)
        output_letter = self.wiring.index(position)
        return self.number_to_letter(output_letter)

    def rotate(self): # Rotate the rotor by one position
        self.position = (self.position + 1) % 26
        self.wiring = self.wiring[1:] + self.wiring[:1]

    def is_at_notch(self): # Check if the rotor is at its notch position
        current_letter = chr(self.position + ord('A'))
        return current_letter == self.notch
