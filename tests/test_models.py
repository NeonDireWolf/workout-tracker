# Tests for the classes in main.py

from main import Set

def test_set_volume():
    # Create a set at 135 lbs for 10 reps at RPE 7
    s = Set(weight=135, reps=10, rpe=7)

    # volume is supposed to be weight * reps = 1350
    assert s.volume() == 1350

def test_set_estimate_1rm():
    # Our set is at 225 lbs for 10 reps 
    s = Set(weight=225, reps=10, rpe=2)

    # One rep max is Epley formula
    # weight * (1 + reps / 30)
    assert s.estimate_1rm() == 300