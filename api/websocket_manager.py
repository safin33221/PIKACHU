import asyncio
from concurrent.futures import Future
from typing import Any

from fastapi import WebSocket


class WebSocketManager:
    def __init__(self) -> None:
        self.active_connections: set[WebSocket] = set()
        self.loop: asyncio.AbstractEventLoop | None = None

    async def connect(self, websocket: WebSocket) -> None:
        self.loop = asyncio.get_running_loop()
        await websocket.accept()
        self.active_connections.add(websocket)

    def disconnect(self, websocket: WebSocket) -> None:
        self.active_connections.discard(websocket)

    async def send_json(self, websocket: WebSocket, data: dict[str, object]) -> None:
        await websocket.send_json(data)

    async def broadcast(self, data: dict[str, Any]) -> None:
        disconnected: list[WebSocket] = []

        for websocket in list(self.active_connections):
            try:
                await websocket.send_json(data)
            except Exception:
                disconnected.append(websocket)

        for websocket in disconnected:
            self.disconnect(websocket)

    def broadcast_threadsafe(self, data: dict[str, Any]) -> Future[None] | None:
        if self.loop is None or self.loop.is_closed():
            return None

        return asyncio.run_coroutine_threadsafe(self.broadcast(data), self.loop)
