import pytest 

def paperwork(n, m):
    if n < 0 or m < 0: 
        return 0 
    return n * m

def test_paperwork_positive_values():
    assert paperwork(5, 5) == 25
    assert paperwork(1, 10) == 10

def test_paperwork_negative_n():
    assert paperwork(-5, 5) == 0

def test_paperwork_negative_m():
    assert paperwork(5, -5) == 0

def test_paperwork_both_negative():
    assert paperwork(-5, -5) == 0

def test_paperwork_zero_values():
    assert paperwork(0, 5) == 0
    assert paperwork(5, 0) == 0