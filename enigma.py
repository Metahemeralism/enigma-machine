# enigma.py - Main entry point for the Enigma machine project
import json

def load_rotor_config(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            config = json.load(file)
        return config
    except Exception as e:
        print(f"Error loading config: {e}")
        raise

class SimpleRotor:
    def __init__(self, name, wiring, notch):
        self.name = name
        self.wiring = wiring
        self.notch = notch
        self.position = 0

    def letter_to_number(self, letter):
        return ord(letter.upper()) - ord('A') # Convert letter to number (0-25)

    def number_to_letter(self, number):
        if number not in range(0,26):
            raise ValueError('Number must be in range (0, 25)') # Convert number to letter (0-25)
        else:
            return chr(number + ord('A'))

    def encode_forward(self, letter): # Encode letter forward through the rotor
        position = self.letter_to_number(letter)
        output_letter = self.wiring[position]
        return output_letter

    def encode_backward(self, letter): # Encode letter backward through the rotor
        position = self.letter_to_number(letter)
        output_letter = self.wiring.index(position)
        return self.number_to_letter(output_letter)

    def rotate(self): # Rotate the rotor by one position
        self.position = (self.position + 1) % 26
        self.wiring = self.wiring[1:] + self.wiring[:1]
    
    def is_at_notch(self):
        """Check if the rotor is at its notch position"""
        current_letter = chr(self.position + ord('A'))
        return current_letter == self.notch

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

if __name__ == "__main__":
    config = load_rotor_config("config/rotors.json")
    rotor1 = SimpleRotor("Rotor I", config['rotors']['I'], config['notches']['I'])
    rotor2 = SimpleRotor("Rotor II", config['rotors']['II'], config['notches']['II'])
    rotor3 = SimpleRotor("Rotor III", config['rotors']['III'], config['notches']['III'])

    # Create the enigma machine with all three rotors
    enigma = EnigmaMachine(rotor1, rotor2, rotor3)
    enigma.set_positions(0, 0, 0)  # Set initial positions for testing
    
    # Test encoding before and after stepping
    result1 = rotor1.encode_forward('A')
    print(f"Before step: A -> {result1}")
    
    enigma.step_rotors()
    result2 = rotor1.encode_forward('A')
    print(f"After step: A -> {result2}")
    
    # Test stepping behavior
    print(f"Initial positions: {rotor1.position}, {rotor2.position}, {rotor3.position}")
    print(f"Rotor notches: {rotor1.notch}, {rotor2.notch}, {rotor3.notch}")
    
    # Test normal stepping
    for i in range(10):
        enigma.step_rotors()
        pos_letters = [chr(r.position + ord('A')) for r in [rotor1, rotor2, rotor3]]
        print(f"Step {i+2}: Positions = {pos_letters} ({rotor1.position}, {rotor2.position}, {rotor3.position})")
        
        # Show when notches are reached
        if rotor1.is_at_notch():
            print(f"  -> Rotor 1 at notch {rotor1.notch}!")
        if rotor2.is_at_notch():
            print(f"  -> Rotor 2 at notch {rotor2.notch}!")
