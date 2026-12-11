# Etching tool simulation machine file
from enum import Enum
from datetime import datetime

#defined states for the machine
class State(Enum):
    IDLE = "idle"
    LOADED = "loaded"
    PROCESSING = "processing"
    ERROR = "error"

# exception class, custom error raised when a command isnt allowed in current state
class InvalidTransition(Exception): #would be used like raise InvalidTransition("machine triggered start with no wafer loaded")
    pass


class EtchTool:
    # rulebook: which commans are legal in each state and where they lead
    TRANSITIONS = {
    State.IDLE: {"load_wafer": State.LOADED},
    State.LOADED: {"start_recipe":State.PROCESSING, "unload_wafer":State.IDLE},
    State.PROCESSING: {"finish":State.IDLE, "trigger_alarm":State.ERROR},
    State.ERROR: {"clear_alarm":State.IDLE}
}
    #creates instance of an etching machine with name, idle state, wafer count and history to track stats
    def __init__(self, name="ETCH-001"):
        self.name = name
        self.state = State.IDLE
        self.wafer_count = 0
        self.history = []

    #record function for history attribute. It records time, machine, action, ok status, and state.
    def _record(self, action, ok):
        self.history.append({
            "time": datetime.now().isoformat(timespec="seconds"),
            "machine": self.name,
            "action": action,
            "ok": ok,
            "state": self.state.value
        })

    # do method, it will check the rulebook, logs, raises r changes the state.
    def _do(self, action):
        options = self.TRANSITIONS[self.state]
        if action not in options:
            self._record(action, ok=False)
            raise InvalidTransition(f"{action} not allowed on {self.state}")
        self.state = options[action]
        if action == "finish":
            self.wafer_count += 1
        self._record(action, ok=True)

    # command methods
    def load_wafer(self):
        self._do("load_wafer")

    def start_recipe(self):
        self._do("start_recipe")

    def unload_wafer(self):
        self._do("unload_wafer")

    def finish(self):
        self._do("finish")

    def trigger_alarm(self):
        self._do("trigger_alarm")

    def clear_alarm(self):
        self._do("clear_alarm")



