import pytest
import core.rotor as rotor

@pytest.fixture
def wiring():
    return "EKMFLGDQVZNTOWYHXUSPAIBRCJ"

@pytest.fixture
def notch():
    return "Q"

@pytest.fixture
def rotor(wiring, notch):
    return rotor.Rotor("I", wiring, notch)
