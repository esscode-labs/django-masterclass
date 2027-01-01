"""Logging helpers."""

import logging

logger = logging.getLogger("dispatch")


def log_login(user_id, token):
    logger.info("login ok user=%s", user_id)
