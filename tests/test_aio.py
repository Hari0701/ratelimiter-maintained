import asyncio
import time

from ratelimiter import RateLimiter


def test_alock():
    async def main():
        rl = RateLimiter(max_calls=10, period=0.01)
        assert rl._alock is None

        async with rl:
            pass
        alock = rl._alock
        assert alock

        async with rl:
            pass
        assert rl._alock is alock

    asyncio.run(main())


def test_async_limit_and_callback():
    async def main():
        waits = []

        async def limited(until):
            waits.append(until)

        rl = RateLimiter(max_calls=2, period=0.05, callback=limited)
        times = []

        async def call():
            async with rl:
                times.append(time.time())

        for _ in range(5):
            await call()
        await asyncio.sleep(0)

        assert waits
        # no three calls inside one period (with a little timer slack)
        for first, third in zip(times, times[2:]):
            assert third - first >= 0.045

    asyncio.run(main())


def test_exception_is_not_swallowed():
    async def main():
        async with RateLimiter(max_calls=1, period=0.01):
            raise KeyError("boom")

    try:
        asyncio.run(main())
    except KeyError:
        return
    raise AssertionError("exception was swallowed")
