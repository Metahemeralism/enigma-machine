# machine.py - Implement your Enigma machine class here
from rotor import Rotor

class EnigmaMachine:
    def __init__(self, rotor1, rotor2, rotor3):
        self.rotor1 = rotor1
        self.rotor2 = rotor2
        self.rotor3 = rotor3

    def set_positions(self, pos1, pos2, pos3):
        self.rotor1.position = pos1
        self.rotor2.position = pos2
        self.rotor3.position = pos3

    def step_rotors(self):
        """Step rotors according to Enigma machine logic"""
        # Check if middle rotor should step (double stepping)
        if self.rotor2.is_at_notch():
            self.rotor2.rotate()
            self.rotor3.rotate()
        # Check if right rotor should cause middle rotor to step
        elif self.rotor1.is_at_notch():
            self.rotor2.rotate()
        # Always step the right rotor
        self.rotor1.rotate()