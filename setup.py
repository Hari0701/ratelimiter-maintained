# Original work Copyright 2013 Arnaud Porterie
# Modified work Copyright 2015 Frazer McLean
# Modified in ratelimiter-maintained
#
# Licensed under the Apache License, Version 2.0. See LICENSE.

import re
from setuptools import setup

with open('ratelimiter/__init__.py') as f:
    metadata = dict(re.findall("__([a-z]+)__ = '([^']+)'", f.read()))

with open('README.md', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='ratelimiter-maintained',
    version=metadata['version'],
    description='Drop-in replacement for ratelimiter that works on Python 3.11 to 3.14 '
                '(fixes "asyncio has no attribute coroutine")',
    long_description=long_description,
    long_description_content_type='text/markdown',
    keywords='ratelimiter rate-limiter rate-limit throttle asyncio python3.14 asyncio-coroutine',
    author='Frazer McLean',
    maintainer='Hariharan A T',
    maintainer_email='hari07.at@gmail.com',
    url='https://github.com/Hari0701/ratelimiter-maintained',
    license='Apache-2.0',
    packages=['ratelimiter'],
    python_requires='>=3.8',
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Programming Language :: Python :: 3 :: Only',
    ] + ['Programming Language :: Python :: 3.%d' % v for v in range(8, 15)],
)
