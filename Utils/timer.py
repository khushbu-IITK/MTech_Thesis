# Measures latency
import time

class Timer:
    def __init__(self, label="Timer"):
        self.label = label
        self.elapsed = 0

    def __enter__(self):
        self.start = time.time()
        return self  # return self so you can access elapsed

    def __exit__(self, *args):
        self.elapsed = time.time() - self.start
        if self.label:
            print(f"[Timer] {self.label} - {self.elapsed:.4f}s")


