import logging
import oracledb

from app.config import settings

logger = logging.getLogger(__name__)
_pool: oracledb.ConnectionPool | None = None


def init_pool():
    global _pool
    if not settings.oracle_dsn or not settings.oracle_user:
        logger.warning("Oracle DSN not configured — history storage disabled.")
        return
    logger.info("Initializing Oracle DB connection pool...")
    _pool = oracledb.create_pool(
        user=settings.oracle_user,
        password=settings.oracle_password,
        dsn=settings.oracle_dsn,
        min=1,
        max=5,
        increment=1,
    )
    logger.info("Oracle DB pool ready.")


def get_connection() -> oracledb.Connection | None:
    if _pool is None:
        return None
    return _pool.acquire()
