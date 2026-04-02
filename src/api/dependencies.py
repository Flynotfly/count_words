import asyncio
from concurrent.futures import ProcessPoolExecutor

MAX_CONCURRENT_JOBS = 3
report_semaphore = asyncio.Semaphore(MAX_CONCURRENT_JOBS)
process_pool = ProcessPoolExecutor(max_workers=MAX_CONCURRENT_JOBS)
