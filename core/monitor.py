import os
import platform
import shutil
import time


class Monitor:
    def snapshot(self) -> dict[str, object]:
        disk = shutil.disk_usage(".")
        return {
            "system": platform.system(),
            "release": platform.release(),
            "python": platform.python_version(),
            "timestamp": time.time(),
            "cpu": self._cpu_snapshot(),
            "memory": self._memory_snapshot(),
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": round((disk.used / disk.total) * 100, 2),
            },
        }

    def _cpu_snapshot(self) -> dict[str, object]:
        load_average = None
        if hasattr(os, "getloadavg"):
            try:
                load_average = os.getloadavg()
            except OSError:
                load_average = None

        return {
            "count": os.cpu_count(),
            "load_average": load_average,
        }

    def _memory_snapshot(self) -> dict[str, object]:
        try:
            import psutil
        except ImportError:
            return {"available": False}

        memory = psutil.virtual_memory()
        return {
            "available": True,
            "total": memory.total,
            "used": memory.used,
            "free": memory.available,
            "percent": memory.percent,
        }
