"""Reusable function timing decorator.

The project root must be on Python's import path to import this module.
"""

import functools
import time


def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            if elapsed >= 3600:
                hours, remainder = divmod(elapsed, 3600)
                minutes, seconds = divmod(remainder, 60)
                duration = f"{int(hours)} hours {int(minutes)} minutes {seconds:.3f} seconds"
            elif elapsed >= 60:
                minutes, seconds = divmod(elapsed, 60)
                duration = f"{int(minutes)} minutes {seconds:.3f} seconds"
            elif elapsed >= 1:
                duration = f"{elapsed:.3f} seconds"
            elif elapsed >= 1e-3:
                duration = f"{elapsed * 1e3:.3f} ms"
            elif elapsed >= 1e-6:
                duration = f"{elapsed * 1e6:.3f} µs"
            else:
                duration = f"{elapsed * 1e9:.3f} ns"
            print(f"{func.__name__} took {duration}")
    return wrapper