# plugboard.py - Plugboard (Steckerbrett) implementation for the Enigma machine

class Plugboard:
    """
    Represents the plugboard (Steckerbrett) of the Enigma machine.

    The plugboard sits between the keyboard and the rotors. It swaps pairs of
    letters before the signal enters the rotor chain, and again after it exits.
    Up to 10 pairs can be connected at once; unconnected letters pass through unchanged.
    """

    MAX_PAIRS = 10

    def __init__(self, pairs=None):
        """
        Initialize the plugboard.

        Args:
            pairs: Iterable of 2-character strings or 2-tuples, e.g. ["AB", "CD"] or
                   [("A","B"), ("C","D")]. Defaults to no connections.

        Raises:
            ValueError: If pairs are invalid (duplicates, self-pairs, or too many).
        """
        # Internal mapping: each letter maps to itself unless swapped
        self.mapping = {chr(i + ord('A')): chr(i + ord('A')) for i in range(26)}

        if pairs:
            self._apply_pairs(pairs)

    def _apply_pairs(self, pairs):
        """Parse and validate pairs, then apply them to the mapping."""
        seen = set()

        if len(list(pairs)) > self.MAX_PAIRS:
            raise ValueError(f"Too many pairs: maximum is {self.MAX_PAIRS}.")

        for pair in pairs:
            a, b = pair[0].upper(), pair[1].upper()

            if a == b:
                raise ValueError(f"A letter cannot be paired with itself: '{a}'.")
            if a not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' or b not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
                raise ValueError(f"Invalid characters in pair: '{a}', '{b}'.")
            if a in seen or b in seen:
                raise ValueError(f"Letter already used in another pair: '{a if a in seen else b}'.")

            seen.update([a, b])
            self.mapping[a] = b
            self.mapping[b] = a

    def encode(self, char):
        """
        Swap a character through the plugboard.

        Args:
            char (str): A single uppercase letter (A-Z).

        Returns:
            str: The swapped letter, or the original if unpaired.
        """
        return self.mapping.get(char.upper(), char.upper())

    def get_pairs(self):
        """
        Return the active swap pairs as a list of strings.

        Returns:
            list[str]: e.g. ['AB', 'CD']
        """
        seen = set()
        pairs = []
        for a, b in self.mapping.items():
            if a != b and a not in seen:
                pairs.append(f"{a}{b}")
                seen.update([a, b])
        return pairs

    def __str__(self):
        pairs = self.get_pairs()
        return f"Plugboard(pairs={pairs if pairs else 'none'})"