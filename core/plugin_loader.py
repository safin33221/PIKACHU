import importlib
import os
from typing import Any

from core.event_bus import event_bus

class PluginLoader:

    def __init__(self):

        self.plugins: dict[str, Any] = {}
        self.failures: dict[str, str] = {}

    def load_plugins(self) -> None:

        plugin_dir = "plugins"

        for name, path in self._discover_plugins(plugin_dir).items():

            try:

                module = importlib.import_module(path)
                plugin_class = getattr(module, "Plugin")

                self.plugins[name] = plugin_class()
                self.failures.pop(name, None)

                print(f"[+] Loaded: {name}")
                event_bus.emit("plugin_loaded", {"plugin": name})

            except Exception as e:

                error = str(e)
                self.failures[name] = error

                print(f"[!] Failed: {name} -> {error}")
                event_bus.emit(
                    "plugin_failed",
                    {"plugin": name, "error": error},
                )

    def _discover_plugins(self, plugin_dir: str) -> dict[str, str]:
        discovered: dict[str, str] = {}

        for name in os.listdir(plugin_dir):
            full_path = os.path.join(plugin_dir, name)

            if os.path.isdir(full_path):
                plugin_file = os.path.join(full_path, "plugin.py")
                if os.path.exists(plugin_file):
                    discovered[name] = f"{plugin_dir}.{name}.plugin"
                continue

            base_name, extension = os.path.splitext(name)
            if extension == ".py" and not base_name.startswith("__"):
                discovered[base_name] = f"{plugin_dir}.{base_name}"

        return discovered

    def status(self) -> dict[str, dict[str, str | bool]]:
        plugin_names = set(self.plugins) | set(self.failures)
        return {
            name: {
                "loaded": name in self.plugins,
                "error": self.failures.get(name, ""),
            }
            for name in sorted(plugin_names)
        }

    def execute(self, plugin_name, *args):

        if plugin_name in self.plugins:

            event_bus.emit("plugin_started", {"plugin": plugin_name})
            result = self.plugins[plugin_name].run(*args)
            event_bus.emit(
                "plugin_completed",
                {"plugin": plugin_name, "result": result},
            )
            return result

        return {
            "ok": False,
            "message": f"Plugin not loaded: {plugin_name}",
            "output": "",
        }
