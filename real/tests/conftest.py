import pytest
from realproj import transport


@pytest.fixture(autouse=True)
def _reset_transport():
    transport.reset()
    yield
    transport.reset()
