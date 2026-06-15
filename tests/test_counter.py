def test_initial_number_is_zero(counter_contract):
    # deploy() calls increment once, so the starting value is 1
    # To test the true initial value, deploy a fresh contract
    from src import Counter
    fresh = Counter.deploy()
    assert fresh.number() == 0


def test_set_number(counter_contract):
    counter_contract.set_number(42)
    assert counter_contract.number() == 42


def test_set_number_to_zero(counter_contract):
    counter_contract.set_number(100)
    counter_contract.set_number(0)
    assert counter_contract.number() == 0


def test_set_number_large_value(counter_contract):
    large = 2**128
    counter_contract.set_number(large)
    assert counter_contract.number() == large


def test_set_number_overwrites(counter_contract):
    counter_contract.set_number(10)
    counter_contract.set_number(20)
    assert counter_contract.number() == 20


def test_increment(counter_contract):
    counter_contract.increment()
    assert counter_contract.number() == 2


def test_increment_multiple(counter_contract):
    counter_contract.increment()
    counter_contract.increment()
    counter_contract.increment()
    assert counter_contract.number() == 4


def test_set_then_increment(counter_contract):
    counter_contract.set_number(50)
    counter_contract.increment()
    assert counter_contract.number() == 51