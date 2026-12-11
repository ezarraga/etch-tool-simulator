from etch_tool import EtchTool, State, InvalidTransition
import pytest

def test_normal_cycle_counts_wafer():
    tool = EtchTool()
    tool.load_wafer()
    tool.start_recipe()
    tool.finish()

    assert tool.state == State.IDLE
    assert tool.wafer_count == 1

def test_invalid_cycle_no_wafer():
    tool= EtchTool()
    with pytest.raises(InvalidTransition):
        tool.start_recipe()

def test_invalid_transition():
    tool = EtchTool()
    tool.load_wafer()
    tool.start_recipe()
    with pytest.raises(InvalidTransition):
        tool.load_wafer()

def test_unloading_wafer():
    tool = EtchTool()
    tool.load_wafer()
    tool.unload_wafer()

    assert tool.state == State.IDLE
    assert tool.wafer_count == 0


def test_alarm_trigger_clear_and_reload():
    tool = EtchTool()
    tool.load_wafer()
    tool.start_recipe()
    tool.trigger_alarm()
    tool.clear_alarm()
    tool.load_wafer()
    assert tool.state == State.LOADED
    assert tool.wafer_count == 0

def test_logged_failure_recorded():
    tool = EtchTool()
    with pytest.raises(InvalidTransition):
        tool.unload_wafer()
    assert tool.history[-1]["ok"] is False





