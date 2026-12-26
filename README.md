# ratelimiter-maintained

A drop-in replacement for [ratelimiter](https://github.com/RazerM/ratelimiter) that works on current Python.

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

The behaviour is the same as the original:

- A call is recorded when it **finishes**, so the time your code takes is added to the wait. Slow calls run less often than the limit allows.
- Calls that are running at the same time are not counted until they finish, so several threads can go past the limit together.

If either matters to you, use a different rate limiter.

Packages that depend on `ratelimiter` will still install the original. Both use the same `ratelimiter` folder, so keep only one.

## What changed

- Fixed the import and `async with` on current Python.
- Requires Python 3.8 or newer. Tested on 3.8 to 3.14.

Licensed under the Apache License 2.0, as the original. Original work by Arnaud Porterie and Frazer McLean.
