# plugboard.py - Implement your plugboard class here
class Plugboard:
    def __init__(self, wiring):
        self.wiring = wiring # Dictionary mapping for plugboard connections

    def encode(self, letter):
        return self.wiring.get(letter, letter)

    def decode(self, letter):
        # Reverse the wiring mapping for decoding
        for key, value in self.wiring.items():
            if value == letter:
                return key
        return letter
