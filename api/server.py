from fastapi import Depends, FastAPI, WebSocket

from api.auth import DashboardAuth
from api.dashboard import DashboardService
from api.schemas import CommandRequest
from api.websocket_manager import WebSocketManager
from core.brain import Brain
from core.event_bus import event_bus
from core.monitor import Monitor
from core.plugin_loader import PluginLoader
from core.security import SecurityEngine

app = FastAPI(title="CyberCore API")
brain = Brain()
security = SecurityEngine()
monitor = Monitor()
plugin_loader = PluginLoader()
websocket_manager = WebSocketManager()
auth = DashboardAuth()
dashboard = DashboardService(
    event_bus=event_bus,
    monitor=monitor,
    plugin_loader=plugin_loader,
    websocket_manager=websocket_manager,
)


@app.on_event("startup")
async def startup() -> None:
    plugin_loader.load_plugins()

@app.get("/status")
def status() -> dict[str, object]:

    return {
        "system": "online",
        "name": "CyberCore",
        "commands": brain.available_commands(),
    }


@app.get("/commands")
def commands() -> dict[str, str]:
    return brain.available_commands()


@app.post("/command")
def run_command(request: CommandRequest) -> dict[str, object]:
    if request.command.strip().lower() == "security":
        return security.activate()

    return brain.process(request.command)


@app.get("/dashboard/snapshot", dependencies=[Depends(auth.require_http)])
def dashboard_snapshot() -> dict[str, object]:
    return dashboard.snapshot()


@app.get("/dashboard/plugins", dependencies=[Depends(auth.require_http)])
def dashboard_plugins() -> dict[str, dict[str, str | bool]]:
    return plugin_loader.status()


@app.websocket("/ws/dashboard")
async def dashboard_websocket(websocket: WebSocket) -> None:
    if not await auth.require_websocket(websocket):
        await websocket.close(code=1008)
        return

    await dashboard.stream(websocket)
