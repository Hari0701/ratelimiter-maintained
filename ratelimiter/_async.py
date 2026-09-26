# -*- coding: utf-8 -*-

""" Async support """

# Modified in ratelimiter-maintained for current Python.

import time
import asyncio

from ._sync import RateLimiter


class AsyncRateLimiter(RateLimiter):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Keeps running callbacks from being garbage collected
        self._tasks = set()

    async def __aenter__(self):
        wait = self._try_acquire()
        if wait is not None and self.callback:
            task = asyncio.ensure_future(self.callback(time.time() + wait))
            self._tasks.add(task)
            task.add_done_callback(self._tasks.discard)
        while wait is not None:
            await asyncio.sleep(max(wait, 0))
            wait = self._try_acquire()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass
