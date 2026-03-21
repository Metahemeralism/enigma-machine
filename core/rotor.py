class Rotor:
    def __init__(self, name, wiring, notch):
        self.name = name
        self.wiring = wiring  # Historical wiring configuration
        self.notch = notch    # Historical notch position
        self.ring_setting = 0
        self.position = 0

    def letter_to_number(self, letter):
        return ord(letter.upper()) - ord('A')

    def number_to_letter(self, number):
        if number not in range(0, 26):
            raise ValueError('Number must be in range (0, 25)')
        return chr(number + ord('A'))

    def set_position(self, pos):
        self.position = self.letter_to_number(pos)

    def get_position(self):
        return self.number_to_letter(self.position)

    def advance(self):
        self.position = (self.position + 1) % 26

    def encode_forward(self, char):
        idx = self.letter_to_number(char)
        shifted = (idx + self.position) % 26
        out = (ord(self.wiring[shifted]) - ord('A') - self.position) % 26
        return self.number_to_letter(out)

    def encode_backward(self, char):
        idx = self.letter_to_number(char)
        target = chr((idx + self.position) % 26 + ord('A'))
        out = (self.wiring.index(target) - self.position) % 26
        return self.number_to_letter(out)

    def is_at_notch(self):
        return self.get_position() == self.notch
