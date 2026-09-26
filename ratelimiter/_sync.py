# -*- coding: utf-8 -*-

# Modified in ratelimiter-maintained: a call is counted when it starts, so
# slow calls are not delayed and concurrent calls cannot pass the limit.

import time
import functools
import threading
import collections


class RateLimiter(object):

    """Provides rate limiting for an operation with a configurable number of
    requests for a time period.
    """

    def __init__(self, max_calls, period=1.0, callback=None):
        """Initialize a RateLimiter object which enforces as much as max_calls
        operations on period (eventually floating) number of seconds.
        """
        if period <= 0:
            raise ValueError('Rate limiting period should be > 0')
        if max_calls <= 0:
            raise ValueError('Rate limiting number of calls should be > 0')

        # We're using a deque to store the last execution timestamps, not for
        # its maxlen attribute, but to allow constant time front removal.
        self.calls = collections.deque()

        self.period = period
        self.max_calls = max_calls
        self.callback = callback
        self._lock = threading.Lock()

    def __call__(self, f):
        """The __call__ function allows the RateLimiter object to be used as a
        regular function decorator.
        """
        @functools.wraps(f)
        def wrapped(*args, **kwargs):
            with self:
                return f(*args, **kwargs)
        return wrapped

    def _try_acquire(self):
        """Record a call starting now and return None, or return the number of
        seconds to wait before trying again.
        """
        with self._lock:
            now = time.monotonic()
            # Forget the calls that have left the sliding window.
            while self.calls and now - self.calls[0] >= self.period:
                self.calls.popleft()
            if len(self.calls) < self.max_calls:
                self.calls.append(now)
                return None
            return self.calls[0] + self.period - now

    def __enter__(self):
        wait = self._try_acquire()
        if wait is not None and self.callback:
            t = threading.Thread(target=self.callback, args=(time.time() + wait,))
            t.daemon = True
            t.start()
        # The lock is not held while sleeping
        while wait is not None:
            time.sleep(max(wait, 0))
            wait = self._try_acquire()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass
