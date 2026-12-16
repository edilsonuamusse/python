import pytest
from jar import Jar


def test_init():
    # Default capacity is 12; custom capacity is respected; jar starts empty
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0
    assert Jar(5).capacity == 5
    assert Jar(0).capacity == 0


def test_init_invalid():
    # Negative or non-integer capacities are not allowed
    with pytest.raises(ValueError):
        Jar(-1)
    with pytest.raises(ValueError):
        Jar("12")
    with pytest.raises(ValueError):
        Jar(2.5)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪" * 12


def test_deposit():
    jar = Jar()
    jar.deposit(2)
    assert jar.size == 2
    jar.deposit(10)
    assert jar.size == 12
    # Over capacity must fail and leave the jar unchanged
    with pytest.raises(ValueError):
        jar.deposit(1)
    assert jar.size == 12


def test_deposit_negative():
    jar = Jar()
    with pytest.raises(ValueError):
        jar.deposit(-1)


def test_withdraw():
    jar = Jar()
    jar.deposit(12)
    jar.withdraw(2)
    assert jar.size == 10
    jar.withdraw(10)
    assert jar.size == 0
    # Withdrawing more than available must fail and leave the jar unchanged
    with pytest.raises(ValueError):
        jar.withdraw(1)
    assert jar.size == 0


def test_withdraw_negative():
    jar = Jar()
    jar.deposit(3)
    with pytest.raises(ValueError):
        jar.withdraw(-1)
