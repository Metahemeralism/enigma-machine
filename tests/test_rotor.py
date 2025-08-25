# test_enigma.py - Implement your unit tests here
import pytest
from core.rotor import Rotor

@pytest.fixture
def wiring():
    return "EKMFLGDQVZNTOWYHXUSPAIBRCJ"

@pytest.fixture
def notch():
    return "Q"

@pytest.fixture
def rotor(wiring, notch):
    return Rotor("I", wiring, notch)

def test_rotor_initialisation(rotor, wiring, notch):
    assert rotor.position == 0
    assert rotor.wiring == wiring
    assert rotor.name == "I"
    assert rotor.notch == notch

def test_letter_to_number(rotor):
    assert rotor.letter_to_number("A") == 0
    assert rotor.letter_to_number("B") == 1
    assert rotor.letter_to_number("C") == 2
    assert rotor.letter_to_number("D") == 3
    assert rotor.letter_to_number("E") == 4
    assert rotor.letter_to_number("F") == 5
    assert rotor.letter_to_number("G") == 6
    assert rotor.letter_to_number("H") == 7
    assert rotor.letter_to_number("I") == 8
    assert rotor.letter_to_number("J") == 9
    assert rotor.letter_to_number("K") == 10
    assert rotor.letter_to_number("L") == 11
    assert rotor.letter_to_number("M") == 12
    assert rotor.letter_to_number("N") == 13
    assert rotor.letter_to_number("O") == 14
    assert rotor.letter_to_number("P") == 15
    assert rotor.letter_to_number("Q") == 16
    assert rotor.letter_to_number("R") == 17
    assert rotor.letter_to_number("S") == 18
    assert rotor.letter_to_number("T") == 19
    assert rotor.letter_to_number("U") == 20
    assert rotor.letter_to_number("V") == 21
    assert rotor.letter_to_number("W") == 22
    assert rotor.letter_to_number("X") == 23
    assert rotor.letter_to_number("Y") == 24
    assert rotor.letter_to_number("Z") == 25

def test_number_to_letter(rotor):
    assert rotor.number_to_letter(0) == "A"
    assert rotor.number_to_letter(1) == "B"
    assert rotor.number_to_letter(2) == "C"
    assert rotor.number_to_letter(3) == "D"
    assert rotor.number_to_letter(4) == "E"
    assert rotor.number_to_letter(5) == "F"
    assert rotor.number_to_letter(6) == "G"
    assert rotor.number_to_letter(7) == "H"
    assert rotor.number_to_letter(8) == "I"
    assert rotor.number_to_letter(9) == "J"
    assert rotor.number_to_letter(10) == "K"
    assert rotor.number_to_letter(11) == "L"
    assert rotor.number_to_letter(12) == "M"
    assert rotor.number_to_letter(13) == "N"
    assert rotor.number_to_letter(14) == "O"
    assert rotor.number_to_letter(15) == "P"
    assert rotor.number_to_letter(16) == "Q"
    assert rotor.number_to_letter(17) == "R"
    assert rotor.number_to_letter(18) == "S"
    assert rotor.number_to_letter(19) == "T"
    assert rotor.number_to_letter(20) == "U"
    assert rotor.number_to_letter(21) == "V"
    assert rotor.number_to_letter(22) == "W"
    assert rotor.number_to_letter(23) == "X"
    assert rotor.number_to_letter(24) == "Y"
    assert rotor.number_to_letter(25) == "Z"

def test_encode_forward(rotor):
    assert rotor.encode_forward("A") == "E"
    assert rotor.encode_forward("B") == "K"
    assert rotor.encode_forward("C") == "M"
    assert rotor.encode_forward("D") == "F"
    assert rotor.encode_forward("E") == "L"
    assert rotor.encode_forward("F") == "G"
    assert rotor.encode_forward("G") == "D"
    assert rotor.encode_forward("H") == "Q"
    assert rotor.encode_forward("I") == "V"
    assert rotor.encode_forward("J") == "Z"
    assert rotor.encode_forward("K") == "N"
    assert rotor.encode_forward("L") == "T"
    assert rotor.encode_forward("M") == "O"
    assert rotor.encode_forward("N") == "W"
    assert rotor.encode_forward("O") == "Y"
    assert rotor.encode_forward("P") == "H"
    assert rotor.encode_forward("Q") == "X"
    assert rotor.encode_forward("R") == "U"
    assert rotor.encode_forward("S") == "S"
    assert rotor.encode_forward("T") == "P"
    assert rotor.encode_forward("U") == "A"
    assert rotor.encode_forward("V") == "I"
    assert rotor.encode_forward("W") == "B"
    assert rotor.encode_forward("X") == "R"
    assert rotor.encode_forward("Y") == "C"
    assert rotor.encode_forward("Z") == "J"

def test_encode_backward(rotor):
    assert rotor.encode_backward("A") == "U"
    assert rotor.encode_backward("B") == "L"
    assert rotor.encode_backward("C") == "X"
    assert rotor.encode_backward("D") == "G"
    assert rotor.encode_backward("E") == "K"
    assert rotor.encode_backward("F") == "D"
    assert rotor.encode_backward("G") == "H"
    assert rotor.encode_backward("H") == "P"
    assert rotor.encode_backward("I") == "V"
    assert rotor.encode_backward("J") == "Z"
    assert rotor.encode_backward("K") == "N"
    assert rotor.encode_backward("L") == "T"
    assert rotor.encode_backward("M") == "O"
    assert rotor.encode_backward("N") == "W"
    assert rotor.encode_backward("O") == "Y"
    assert rotor.encode_backward("P") == "A"
    assert rotor.encode_backward("Q") == "I"
    assert rotor.encode_backward("R") == "J"
    assert rotor.encode_backward("S") == "S"
    assert rotor.encode_backward("T") == "R"
    assert rotor.encode_backward("U") == "F"
    assert rotor.encode_backward("V") == "C"
    assert rotor.encode_backward("W") == "B"
    assert rotor.encode_backward("X") == "Q"
    assert rotor.encode_backward("Y") == "E"
    assert rotor.encode_backward("Z") == "H"