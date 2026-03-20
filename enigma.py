# enigma.py - Main entry point for the Enigma machine project
from core.machine import EnigmaMachine
from core.rotor import Rotor
from utils import load_rotor_config
import json

def load_rotor_config(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            config = json.load(file)
        return config
    except Exception as e:
        print(f"Error loading config: {e}")
        raise

if __name__ == "__main__":
    config = load_rotor_config("config/rotors.json")
    rotor1 = Rotor("Rotor I", config['rotors']['I'], config['notches']['I'])
    rotor2 = Rotor("Rotor II", config['rotors']['II'], config['notches']['II'])
    rotor3 = Rotor("Rotor III", config['rotors']['III'], config['notches']['III'])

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
