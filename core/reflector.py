# reflector.py - Implement your reflector class here
class Reflector:
    def __init__(self, wiring=None):
        self.wiring = wiring if wiring else "YRUHQSLDPXNGOKMIEBFZCWVJAT" # Historical reflector wiring (Reflector B)
        self.mapping = {chr(i + ord('A')): self.wiring[i] for i in range(26)} # Create a mapping for the reflector
        self.validate_wiring()

    def validate_wiring(self):
        if len(self.wiring) != 26:
            raise ValueError("Reflector wiring must be 26 characters long.")
        if set(self.wiring) != set('ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
            raise ValueError("Reflector wiring must contain each letter A-Z exactly once.")
        for char in self.wiring:
            if self.mapping[char] == char:
                raise ValueError(f"Reflector cannot map a letter to itself: '{char}'.")
            if self.mapping[self.mapping[char]] != char:
                raise ValueError(f"Reflector wiring must be reciprocal: '{char}' maps to '{self.mapping[char]}', but '{self.mapping[char]}' maps to '{self.mapping[self.mapping[char]]}'.")

    def encode(self, char):
        return self.mapping.get(char.upper(), char.upper())
    

    def __str__(self):
        return f"Reflector(wiring='{self.wiring}')"