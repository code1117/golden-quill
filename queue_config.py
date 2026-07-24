
"""Creates the Redis connection and document-processing queue."""

from redis import Redis
from rq import Queue


REDIS_URL = "redis://localhost:6379/0"

redis_connection = Redis.from_url(REDIS_URL)

document_queue = Queue(
    "document-processing",
    connection=redis_connection,
)