"""
Rotor implementation for the Enigma machine.
"""

class Rotor:
    """
    Represents a rotor in the Enigma machine.
    
    A rotor is a disc with 26 electrical contacts on each side. It implements a 
    substitution cipher that changes as the rotor rotates.
    """
    
    def __init__(self, wiring, notch, position=0, ring_setting=0):
        """
        Initialize a rotor.
        
        Args:
            wiring (str): 26-character string representing the rotor's internal wiring
            notch (str): Character(s) indicating when this rotor should advance the next rotor
            position (int): Current position of the rotor (0-25)
            ring_setting (int): Ring setting offset (0-25)
        """
        self.wiring = wiring.upper()
        self.notch = notch.upper()
        self.position = position % 26
        self.ring_setting = ring_setting % 26
        
        # Create reverse wiring for backward pass
        self.reverse_wiring = [''] * 26
        for i, char in enumerate(self.wiring):
            self.reverse_wiring[ord(char) - ord('A')] = chr(i + ord('A'))
        self.reverse_wiring = ''.join(self.reverse_wiring)
    
    def encode_forward(self, char):
        """
        Encode a character in the forward direction (right to left).
        
        Args:
            char (str): Input character (A-Z)
            
        Returns:
            str: Encoded character
        """
        # Apply rotor position and ring setting
        offset = (ord(char) - ord('A') + self.position - self.ring_setting) % 26
        encoded_char = self.wiring[offset]
        
        # Adjust output for rotor position and ring setting
        output_offset = (ord(encoded_char) - ord('A') - self.position + self.ring_setting) % 26
        return chr(output_offset + ord('A'))
    
    def encode_backward(self, char):
        """
        Encode a character in the backward direction (left to right).
        
        Args:
            char (str): Input character (A-Z)
            
        Returns:
            str: Encoded character
        """
        # Apply rotor position and ring setting
        offset = (ord(char) - ord('A') + self.position - self.ring_setting) % 26
        encoded_char = self.reverse_wiring[offset]
        
        # Adjust output for rotor position and ring setting
        output_offset = (ord(encoded_char) - ord('A') - self.position + self.ring_setting) % 26
        return chr(output_offset + ord('A'))
    
    def advance(self):
        """
        Advance the rotor by one position.
        
        Returns:
            bool: True if this rotor should advance the next rotor (at notch position)
        """
        at_notch = chr(self.position + ord('A')) in self.notch
        self.position = (self.position + 1) % 26
        return at_notch
    
    def set_position(self, position):
        """
        Set the rotor position.
        
        Args:
            position (str or int): Position as character (A-Z) or number (0-25)
        """
        if isinstance(position, str):
            self.position = ord(position.upper()) - ord('A')
        else:
            self.position = position % 26
    
    def set_ring_setting(self, ring_setting):
        """
        Set the ring setting.
        
        Args:
            ring_setting (str or int): Ring setting as character (A-Z) or number (0-25)
        """
        if isinstance(ring_setting, str):
            self.ring_setting = ord(ring_setting.upper()) - ord('A')
        else:
            self.ring_setting = ring_setting % 26
    
    def get_position(self):
        """
        Get the current rotor position as a character.
        
        Returns:
            str: Current position (A-Z)
        """
        return chr(self.position + ord('A'))
    
    def __str__(self):
        return f"Rotor(position={self.get_position()}, notch={self.notch})"
