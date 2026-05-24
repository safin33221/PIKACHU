import datetime
from collections.abc import Callable
from typing import Any


class EventBus:

    def __init__(self):

        self.listeners: dict[str, list[Callable[[dict[str, Any]], None]]] = {}
        self.history: list[dict[str, Any]] = []

    def subscribe(self, event: str, callback: Callable[[dict[str, Any]], None]) -> None:

        if event not in self.listeners:

            self.listeners[event] = []

        self.listeners[event].append(callback)

    def emit(self, event: str, data: dict[str, Any] | None = None) -> dict[str, Any]:
        event_record = {
            "event": event,
            "data": data or {},
            "timestamp": datetime.datetime.now(datetime.UTC).isoformat(),
        }

        self.history.append(event_record)
        self.history = self.history[-100:]

        callbacks = self.listeners.get(event, []) + self.listeners.get("*", [])
        for callback in callbacks:
            callback(event_record)

        return event_record

    def recent_events(self, limit: int = 50) -> list[dict[str, Any]]:
        return self.history[-limit:]


event_bus = EventBus()
