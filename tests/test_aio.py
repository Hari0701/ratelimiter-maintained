import asyncio
import time

from ratelimiter import RateLimiter


def test_concurrent_slow_calls_stay_within_limit():
    async def main():
        rl = RateLimiter(max_calls=2, period=0.1)
        starts = []

        async def call():
            async with rl:
                starts.append(time.monotonic())
                await asyncio.sleep(0.3)

        await asyncio.gather(*(call() for _ in range(6)))
        for first, third in zip(starts, starts[2:]):
            assert third - first >= 0.095

    asyncio.run(main())


def test_same_limiter_in_two_event_loops():
    rl = RateLimiter(max_calls=1, period=0.02)

    async def main():
        async def call():
            async with rl:
                pass

        await asyncio.gather(call(), call())

    asyncio.run(main())
    asyncio.run(main())


def test_cancelled_wait_does_not_use_a_slot():
    async def main():
        rl = RateLimiter(max_calls=1, period=0.2)

        async def call():
            async with rl:
                pass

        await call()
        waiting = asyncio.ensure_future(call())
        await asyncio.sleep(0.01)
        waiting.cancel()
        await asyncio.sleep(0)
        assert len(rl.calls) == 1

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
