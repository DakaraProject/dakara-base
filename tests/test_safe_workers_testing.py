import sys
from queue import Queue
from textwrap import dedent
from threading import Event
from types import TracebackType

import pytest

from dakara_base.safe_workers import BaseWorker
from dakara_base.safe_workers.testing import assert_worker_no_errors


class MyException(Exception):
    pass


@pytest.fixture
def traceback() -> TracebackType:
    try:
        raise MyException()

    except MyException:
        _, _, tb = sys.exc_info()

    return tb


class TestAssertWorkerNoErrors:
    def test_empty(self):
        """Test a worker with an empty queue."""
        errors = Queue()
        worker = BaseWorker(Event(), errors)
        assert errors.empty()

        assert_worker_no_errors(worker)

    def test_none(self):
        """Test a worken with a dataless queue."""
        errors = Queue()
        worker = BaseWorker(Event(), errors)
        errors.put_nowait((None, None, None))

        outcome = dedent("""\
            Worker BaseWorker.* is in failed state:
            0: None: None
            None""")

        with pytest.raises(AssertionError, match=outcome):
            assert_worker_no_errors(worker)

    def test_error(self, traceback):
        """Test a worken with a dataless queue."""
        errors = Queue()
        worker = BaseWorker(Event(), errors)
        errors.put_nowait((MyException, MyException("error message"), traceback))

        outcome = dedent("""\
            Worker BaseWorker.* is in failed state:
            0: MyException: error message
              File.*""")

        with pytest.raises(AssertionError, match=outcome):
            assert_worker_no_errors(worker)
