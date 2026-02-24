import threading
import time


class PomodoroTimer:
    def __init__(self, work_seconds: int = 25 * 60, break_seconds: int = 5 * 60) -> None:
        self.work_seconds = work_seconds
        self.break_seconds = break_seconds
        self.mode = 'work'  # 'work' or 'break'
        self.remaining = work_seconds
        self.running = False
        self._lock = threading.Lock()
        self._thread: threading.Thread | None = None

    def _loop(self) -> None:
        while True:
            with self._lock:
                if not self.running or self.remaining <= 0:
                    if self.remaining <= 0:
                        self.running = False
                    break
                self.remaining -= 1
            time.sleep(1)

    def start(self, mode: str | None = None) -> None:
        with self._lock:
            if mode in ('work', 'break') and mode != self.mode:
                self.mode = mode
                self.remaining = self.work_seconds if self.mode == 'work' else self.break_seconds

            if self.running:
                return

            self.running = True
            self._thread = threading.Thread(target=self._loop, daemon=True)
            self._thread.start()

    def stop(self) -> None:
        with self._lock:
            self.running = False

    def reset(self) -> None:
        with self._lock:
            self.running = False
            self.remaining = self.work_seconds if self.mode == 'work' else self.break_seconds

    def get_state(self) -> dict:
        with self._lock:
            return {
                'mode': self.mode,
                'remaining': self.remaining,
                'running': self.running,
            }
