# Enigma Machine Simulator


## Project Structure

```
enigma/
├── core/                 # Core Enigma machine components
│   ├── rotor.py         # Rotor implementation with stepping logic
│   ├── reflector.py     # Reflector implementation with validation
│   ├── plugboard.py     # Plugboard (Steckerbrett) implementation
│   └── machine.py       # Complete Enigma machine assembly
├── config/              # Historical configuration data
│   ├── rotors.json      # Rotor wirings and specifications
│   └── reflectors.json  # Reflector wirings and specifications
├── interfaces/          # User interfaces
│   ├── cli.py          # Command-line interface
│   └── gui.py          # Graphical interface (tkinter)
├── tests/              # Unit tests
│   └── test_enigma.py  # Comprehensive test suite
├── utils/              # Utility functions
│   └── __init__.py     # Helper functions and utilities
└── enigma.py           # Main entry point
```

## Getting Started

1. Implement the core components in the `core/` directory
2. Add historical rotor and reflector data to the `config/` files
3. Build the user interfaces in `interfaces/`
4. Write tests in `tests/`
5. Add utility functions in `utils/`

