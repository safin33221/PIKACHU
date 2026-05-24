import asyncio
from contextlib import suppress
from typing import Any

from fastapi import WebSocket
from starlette.websockets import WebSocketDisconnect

from api.websocket_manager import WebSocketManager
from core.event_bus import EventBus
from core.monitor import Monitor
from core.plugin_loader import PluginLoader


class DashboardService:
    def __init__(
        self,
        event_bus: EventBus,
        monitor: Monitor,
        plugin_loader: PluginLoader,
        websocket_manager: WebSocketManager,
        stats_interval: float = 2.0,
    ) -> None:
        self.event_bus = event_bus
        self.monitor = monitor
        self.plugin_loader = plugin_loader
        self.websocket_manager = websocket_manager
        self.stats_interval = stats_interval
        self.event_bus.subscribe("*", self._handle_event)

    def snapshot(self) -> dict[str, Any]:
        return {
            "system": self.monitor.snapshot(),
            "plugins": self.plugin_loader.status(),
            "events": self.event_bus.recent_events(),
        }

    async def stream(self, websocket: WebSocket) -> None:
        await self.websocket_manager.connect(websocket)
        stats_task = asyncio.create_task(self._stats_loop(websocket))

        try:
            await self.websocket_manager.send_json(
                websocket,
                {"type": "snapshot", "data": self.snapshot()},
            )
            while True:
                message = await websocket.receive_json()
                await self._handle_client_message(websocket, message)
        except WebSocketDisconnect:
            pass
        finally:
            stats_task.cancel()
            with suppress(asyncio.CancelledError):
                await stats_task
            self.websocket_manager.disconnect(websocket)

    async def _stats_loop(self, websocket: WebSocket) -> None:
        while True:
            await asyncio.sleep(self.stats_interval)
            await self.websocket_manager.send_json(
                websocket,
                {"type": "stats", "data": self.monitor.snapshot()},
            )

    async def _handle_client_message(
        self,
        websocket: WebSocket,
        message: dict[str, Any],
    ) -> None:
        message_type = message.get("type")
        if message_type == "ping":
            await self.websocket_manager.send_json(
                websocket,
                {"type": "pong", "data": {}},
            )
        elif message_type == "snapshot":
            await self.websocket_manager.send_json(
                websocket,
                {"type": "snapshot", "data": self.snapshot()},
            )
        else:
            await self.websocket_manager.send_json(
                websocket,
                {
                    "type": "error",
                    "data": {"message": f"Unknown message type: {message_type}"},
                },
            )

    def _handle_event(self, event: dict[str, Any]) -> None:
        self.websocket_manager.broadcast_threadsafe(
            {"type": "event", "data": event},
        )
