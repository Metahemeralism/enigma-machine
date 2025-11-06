# Enigma Machine Simulator

This projects the German Army's Enigma machine used during World War II which was successful in encrypting messages. 

## Features

- **Rotor Simulation**: Accurately models the behavior of Enigma rotors, including stepping and turnover mechanisms.
- **Plugboard Configuration**: Allows for customizable plugboard settings to enhance encryption complexity.
- **Reflector Implementation**: Simulates the reflector's role in the Enigma machine, ensuring proper signal routing.
- **User Interfaces**: Provides both command-line and graphical interfaces for user interaction.

## Background

The Enigma machine was a cipher device used by the German military during World War II to encrypt secret messages. Its complex system of rotors, plugboards, and reflectors made it one of the most challenging codes to break at the time. This project aims to simulate the Enigma machine's functionality, allowing users to understand its inner workings and experiment with encryption and decryption processes.

The machine was successfully broken by Allied cryptanalysts, most notably by the team at Bletchley Park led by Alan Turing. Their work laid the foundation for modern computer science and artificial intelligence.

The specific machine simulated in this project is based on the historical Wehrmacht Enigma model used by the German Army. This model had a choice of 5 rotor configurations of which only 3 could be used at a time.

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
│   └── plugboard_mappings.json  # Plugboard wirings and specifications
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

