import threading
import time

from ratelimiter import RateLimiter


def test_slow_calls_are_not_delayed_further():
    # https://github.com/RazerM/ratelimiter/issues/15
    rl = RateLimiter(max_calls=1, period=0.1)
    start = time.monotonic()
    for _ in range(3):
        with rl:
            time.sleep(0.1)
    # the original took about 0.5s here
    assert time.monotonic() - start < 0.4


def test_concurrent_threads_stay_within_limit():
    rl = RateLimiter(max_calls=2, period=0.1)
    starts = []

    def call():
        with rl:
            starts.append(time.monotonic())
            time.sleep(0.3)

    threads = [threading.Thread(target=call) for _ in range(6)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    starts.sort()
    for first, third in zip(starts, starts[2:]):
        assert third - first >= 0.095


def test_callback_runs_once_per_wait():
    waits = []
    rl = RateLimiter(max_calls=1, period=0.05, callback=waits.append)
    for _ in range(3):
        with rl:
            pass
    time.sleep(0.05)
    assert len(waits) == 2
