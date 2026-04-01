import asyncio


MAX_CONCURRENT_JOBS = 3
report_semaphore = asyncio.Semaphore(MAX_CONCURRENT_JOBS)
