"""Linux 시스템 메트릭 수집 (/proc, /sys 기반)"""
import psutil
import time

class SystemMonitor:
    def __init__(self):
        self._last_net = psutil.net_io_counters()
        self._last_time = time.time()

    def get_cpu(self):
        return {
            "percent": psutil.cpu_percent(interval=None),
            "per_core": psutil.cpu_percent(interval=None, percpu=True),
            "count": psutil.cpu_count(),
        }

    def get_memory(self):
        m = psutil.virtual_memory()
        return {
            "total_mb": round(m.total / 1024 / 1024, 1),
            "used_mb": round(m.used / 1024 / 1024, 1),
            "available_mb": round(m.available / 1024 / 1024, 1),
            "percent": m.percent,
        }

    def get_disk(self):
        d = psutil.disk_usage('/')
        return {
            "total_gb": round(d.total / 1024 / 1024 / 1024, 1),
            "used_gb": round(d.used / 1024 / 1024 / 1024, 1),
            "free_gb": round(d.free / 1024 / 1024 / 1024, 1),
            "percent": d.percent,
        }

    def get_network(self):
        now = psutil.net_io_counters()
        now_time = time.time()
        elapsed = max(now_time - self._last_time, 0.001)
        sent_rate = (now.bytes_sent - self._last_net.bytes_sent) / elapsed / 1024
        recv_rate = (now.bytes_recv - self._last_net.bytes_recv) / elapsed / 1024
        self._last_net = now
        self._last_time = now_time
        return {
            "total_sent_mb": round(now.bytes_sent / 1024 / 1024, 2),
            "total_recv_mb": round(now.bytes_recv / 1024 / 1024, 2),
            "sent_kbps": round(sent_rate, 2),
            "recv_kbps": round(recv_rate, 2),
        }

    def get_uptime(self):
        return round(time.time() - psutil.boot_time())

    def get_all(self):
        return {
            "cpu": self.get_cpu(),
            "memory": self.get_memory(),
            "disk": self.get_disk(),
            "network": self.get_network(),
            "uptime": self.get_uptime(),
        }
