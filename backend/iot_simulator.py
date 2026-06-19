"""가상 IoT 디바이스 시뮬레이터 (4 sensors)"""
import math
import time
import random

class IoTSimulator:
    def __init__(self):
        self.t0 = time.time()
        self._motion_state = False
        self._motion_cooldown = 0

    def _t(self):
        return time.time() - self.t0

    def get_temperature(self):
        return round(25 + 5 * math.sin(self._t() / 30) + random.uniform(-0.5, 0.5), 2)

    def get_humidity(self):
        return round(60 + 15 * math.cos(self._t() / 45) + random.uniform(-1, 1), 2)

    def get_light(self):
        val = 500 + 400 * math.sin(self._t() / 60) + random.uniform(-30, 30)
        return round(max(0, val), 1)

    def get_motion(self):
        if self._motion_cooldown > 0:
            self._motion_cooldown -= 1
            return self._motion_state
        if random.random() < 0.05:
            self._motion_state = True
            self._motion_cooldown = random.randint(3, 8)
        else:
            self._motion_state = False
        return self._motion_state

    def get_all(self):
        return {
            "temperature": self.get_temperature(),
            "humidity": self.get_humidity(),
            "light": self.get_light(),
            "motion": self.get_motion(),
        }
