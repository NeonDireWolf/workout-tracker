# Tests for the classes in main.py

from main import Set
from main import Exercise
from main import Workout 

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

def test_workout_total_volume():
    # Our workout will have 2 exercises within it. Both exercises will have 2 sets within it.
    # Weight will be 100. Reps will be 10 across all sets.
    workout = Workout("2026-12-10")

    e1 = Exercise(library_id=1, notes=None)
    e2 = Exercise(library_id=2, notes=None)

    e1.add_set(Set(100, 10, 5))
    e1.add_set(Set(100, 10, 5))
    e2.add_set(Set(100, 10, 5))
    e2.add_set(Set(100, 10, 5))

    workout.add_exercise(e1)
    workout.add_exercise(e2)

    result = workout.total_volume()
    assert result == 4000

def test_exercise_average_rpe():
    # Test one exercise with 3 sets in it. All have different RPEs.
    e1 = Exercise(library_id=1, notes=None)

    e1.add_set(Set(225, 10, 10))
    e1.add_set(Set(225, 8, 8))
    e1.add_set(Set(225, 6, 6))

    result = e1.average_rpe()
    assert result == 8 

def test_exercise_average_rpe_empty():
    # Test exercise if rpe is zero
    e1 = Exercise(library_id=1, notes=None)

    result = e1.average_rpe()
    assert result == 0 

    
    

