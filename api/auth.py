import json
import os
import secrets
from pathlib import Path

from fastapi import Header, HTTPException, Query, WebSocket, status


class DashboardAuth:
    def __init__(self, config_path: str = "data/config.json") -> None:
        self.config_path = Path(config_path)

    def token(self) -> str | None:
        config = self._read_config()
        token_env = config.get("dashboard_token_env", "CYBERCORE_DASHBOARD_TOKEN")
        token = os.getenv(token_env) or config.get("dashboard_token")
        return token or None

    def is_enabled(self) -> bool:
        config = self._read_config()
        return bool(config.get("dashboard_auth_enabled", True))

    def verify(self, token: str | None) -> bool:
        if not self.is_enabled():
            return True

        expected = self.token()
        if not expected or not token:
            return False

        return secrets.compare_digest(expected, token)

    def require_http(
        self,
        authorization: str | None = Header(default=None),
        token: str | None = Query(default=None),
    ) -> None:
        candidate = self._extract_token(authorization, token)
        if not self.verify(candidate):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Dashboard authentication failed",
            )

    async def require_websocket(self, websocket: WebSocket) -> bool:
        authorization = websocket.headers.get("authorization")
        token = websocket.query_params.get("token")
        return self.verify(self._extract_token(authorization, token))

    def _extract_token(
        self,
        authorization: str | None,
        query_token: str | None,
    ) -> str | None:
        if authorization and authorization.lower().startswith("bearer "):
            return authorization[7:].strip()
        return query_token

    def _read_config(self) -> dict[str, object]:
        if not self.config_path.exists():
            return {}

        with self.config_path.open("r") as file:
            return json.load(file)
