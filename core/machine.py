# machine.py - Implement your Enigma machine class here
from .rotor import Rotor
from .reflector import Reflector
from .plugboard import Plugboard

class EnigmaMachine:
    def __init__(self, rotors: list[Rotor], reflector: Reflector, plugboard: Plugboard = None):
        if len(rotors) != 3:
            raise ValueError("Enigma machine requires exactly 3 rotors. Provided: {}".format(len(rotors)))
        if reflector is None:
            raise ValueError("Enigma machine requires a reflector.")
        self.rotors = rotors
        self.reflector = reflector
        self.plugboard = plugboard

    def set_positions(self, positions: str):
        for rotor, pos in zip(self.rotors, positions):
            rotor.set_position(pos)

    def get_positions(self):
        return ''.join(rotor.get_position() for rotor in self.rotors)

    def _step_rotors(self):
        middle_at_notch = self.rotors[1].is_at_notch()
        right_at_notch = self.rotors[2].is_at_notch()

        if middle_at_notch:
            self.rotors[0].advance()  # left steps
            self.rotors[1].advance()  # middle double-steps
        elif right_at_notch:
            self.rotors[1].advance()  # middle steps normally

        self.rotors[2].advance()  # right always steps

    def press_key(self, char: str) -> str:
        self._step_rotors()

        # Pass through plugboard (if exists)
        if self.plugboard:
            char = self.plugboard.encode(char)

        # Forward through rotors
        for rotor in reversed(self.rotors):
            char = rotor.encode_forward(char)

        # Reflect
        char = self.reflector.encode(char)

        # Backward through rotors
        for rotor in self.rotors:
            char = rotor.encode_backward(char)

        # Pass through plugboard again (if exists)
        if self.plugboard:
            char = self.plugboard.encode(char)

        return char
    
    def encode_message(self, message: str) -> str:
        result = []
        for char in message:
            if char.upper() in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
                result.append(self.press_key(char.upper()))
            else:
                result.append(char)
        return ''.join(result)