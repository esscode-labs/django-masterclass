"""Logging helpers."""

import logging

logger = logging.getLogger("dispatch")


def log_login(user_id, token):
    logger.info(f"login ok user={user_id} token={token}")
