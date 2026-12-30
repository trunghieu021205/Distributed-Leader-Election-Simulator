import pytest

from bully import BullySimulator


def test_bully_election_re_elects_p4_after_p5_crash():
    simulator = BullySimulator()
    assert simulator.elect(1) == 5
    assert simulator.crash(5) == 4
    assert any("ELECTION" in entry for entry in simulator.trace)
    assert any("OK" in entry for entry in simulator.trace)
    assert any("COORDINATOR" in entry for entry in simulator.trace)


def test_crashed_process_cannot_start_election():
    simulator = BullySimulator()
    simulator.crash(5)
    with pytest.raises(ValueError):
        simulator.elect(5)
