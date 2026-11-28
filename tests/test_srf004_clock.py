import pytest

from experiments.srf004.causal_order import CausalOrderError
from experiments.srf004.relational_clock import (
    ClockReading, RelationalClock, TickCalibration,
)


def test_clock_reading_is_exact_when_all_ticks_are_comparable():
    clock = RelationalClock(
        nodes={0, 1, 2, 3, 4},
        edges={(0, 1), (1, 2), (2, 3), (3, 4)},
        ticks=(1, 3),
    )
    assert clock.reading_at(2) == ClockReading(1, 1)
    assert clock.reading_at(4) == ClockReading(2, 2)


def test_incomparable_tick_produces_interval_not_arbitrary_total_order():
    clock = RelationalClock(
        nodes={0, 1, 2},
        edges={(0, 1)},
        ticks=(2,),
    )
    reading = clock.reading_at(0)
    assert reading == ClockReading(0, 1)
    assert not reading.exact
    assert reading.ambiguous_ticks == 1


def test_elapsed_ticks_count_causal_interval():
    clock = RelationalClock(
        nodes={0, 1, 2, 3, 4},
        edges={(0, 1), (1, 2), (2, 3), (3, 4)},
        ticks=(1, 2, 4),
    )
    assert clock.elapsed_ticks(0, 3) == ClockReading(2, 2)


def test_elapsed_ticks_bounds_incomparable_tick():
    clock = RelationalClock(
        nodes={0, 1, 2},
        edges={(0, 1)},
        ticks=(2,),
    )
    assert clock.elapsed_ticks(0, 1) == ClockReading(0, 1)


def test_clock_ticks_must_form_a_chain():
    with pytest.raises(CausalOrderError):
        RelationalClock(nodes={0, 1}, edges=set(), ticks=(0, 1))


def test_clock_rejects_unknown_events():
    clock = RelationalClock(nodes={0, 1}, edges={(0, 1)}, ticks=(0,))
    with pytest.raises(CausalOrderError):
        clock.reading_at(3)


def test_tick_calibration_is_explicit_and_uncertainty_propagates():
    calibration = TickCalibration(units_per_tick=0.25, uncertainty_units=0.02)
    assert calibration.convert(ClockReading(2, 4)) == (0.5, 1.02)


def test_tick_calibration_rejects_invalid_scale():
    with pytest.raises(ValueError):
        TickCalibration(units_per_tick=0).convert(ClockReading(0, 1))
