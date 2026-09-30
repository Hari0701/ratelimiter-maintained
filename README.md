# ratelimiter-maintained

A replacement, with the same API, for [ratelimiter](https://github.com/RazerM/ratelimiter) that works on current Python.

ratelimiter 1.2.0 fails on import on Python 3.11+ with `AttributeError: module 'asyncio' has no attribute 'coroutine'`. This doesn't.

```bash
pip uninstall ratelimiter
pip install ratelimiter-maintained
```

Your code stays the same:

```python
from ratelimiter import RateLimiter

@RateLimiter(max_calls=10, period=1)
def do_something():
    pass

rate_limiter = RateLimiter(max_calls=10, period=1)

with rate_limiter:
    do_something()

async def main():
    async with rate_limiter:
        ...
```

An optional `callback(until)` is called when a call has to wait. With `async with`, the callback must be a coroutine function.

## How the limit is counted

At most `max_calls` calls **start** within any `period` seconds. This holds for threads and asyncio tasks sharing one limiter. A call that is cancelled while waiting does not count.

This differs from ratelimiter 1.2.0, which counted a call when it finished. There, slow calls waited longer than needed, and calls running at the same time could go past the limit. If you depend on that timing, install `ratelimiter-maintained==1.2.1`.

Waiting calls are not served in any guaranteed order.

Packages that depend on `ratelimiter` will still install the original. Both use the same `ratelimiter` folder, so keep only one.

## What changed

2.0.0

- Calls are counted when they start, not when they finish.
- Calls running at the same time can no longer exceed the limit.

1.2.1

- Fixed the import and `async with` on current Python.
- Requires Python 3.8 or newer. Tested on 3.8 to 3.14.

Licensed under the Apache License 2.0, as the original. Original work by Arnaud Porterie and Frazer McLean.
