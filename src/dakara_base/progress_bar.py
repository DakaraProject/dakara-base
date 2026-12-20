"""Progress bar module.

This module regroups utilities for managing a progress bar.

Two different bars are provided in the module.

The `progress_bar` is a progress bar that can display a descriptive text to
inform which task is going on:

>>> items = ["one", "two", "three"]
>>> for item in progress_bar(items, text="brief description of the task"):
...     pass

The text adapts to the screen width using the `ShrinkableTextWidget` widget.

The `null_bar` is a pseudo progress bar that does not display progress. It was
initialy designed to be used on logs with the same interface as a bar, in order
to not pollute the log file.

>>> items = ["one", "two", "three"]
>>> for item in null_bar(items, text="brief description of the task"):
...     pass

The text is displayed as a log entry.

The `BarType` class is a type to which `progress_bar` and `null_bar` correspond.
"""

import logging
from typing import Any, Iterable, Protocol, TypeVar

import progressbar
from progressbar.bar import ProgressBarMixinBase
from progressbar.widgets import Data, WidgetBase

from dakara_base.utils import truncate_message

logger = logging.getLogger(__name__)


class ShrinkableTextWidget(WidgetBase):
    """Widget which size auto-shrinks with terminal width.

    It contains a descriptive text using by default one quarter of the screen
    width, which can be truncated by the middle if it does not fit.
    """

    def __init__(self, text: str, ratio: float = 0.25) -> None:
        super().__init__()

        assert len(text) > 5, "Text too short"
        self.text: str = text
        """Text to display on screen."""

        self.ratio: float = ratio
        """Ratio of screen width to use for text."""

    def __call__(self, progress: ProgressBarMixinBase, data: Data) -> str:
        # set widget width to a fraction of terminal width
        width = int(progress.term_width * self.ratio)

        # truncate text if necessary
        return truncate_message(self.text, width, position="middle").ljust(width)


T = TypeVar("T")


class BarType(Protocol):
    def __call__(
        self, iterator: Iterable[T], *args: Any, text: str | None = None, **kwargs: Any
    ) -> Iterable[T]: ...


def progress_bar(
    iterator: Iterable[T], *args: Any, text: str | None = None, **kwargs: Any
) -> Iterable[T]:
    """Iterable that gives the default un-muted progress bar for the project.

    It prints an optionnal shrinkable text (if a text is provided), a
    percentage progress, a progress bar and an adaptative ETA.

    Args:
        iterator: Iterable of items to use the bar with.
        text: Text to display describing the current operation.

    Returns:
        Item handled by the progress bar.
    """
    widgets: list[WidgetBase | str] = kwargs.get("widgets") or []

    # add optional text widget
    if text:
        widgets.extend([ShrinkableTextWidget(text), " "])

    # add other widgets
    widgets.extend(
        [
            progressbar.Percentage(),
            " ",
            progressbar.Bar(),  # type: ignore[no-untyped-call]
            " ",
            progressbar.Timer(),
            " ",
            progressbar.AdaptiveETA(),  # type: ignore[no-untyped-call]
        ]
    )

    # create progress bar
    kwargs.update({"widgets": widgets})
    bar = progressbar.ProgressBar(*args, **kwargs)
    progressbar.streams.wrap_stderr()
    progressbar.streams.wrap_logging()
    try:
        with bar as progress:
            for item in progress(iterator):
                yield item

    finally:
        progressbar.streams.unwrap_logging()
        progressbar.streams.unwrap_stderr()


def null_bar(
    iterator: Iterable[T], *args: Any, text: str | None = None, **kwargs: Any
) -> Iterable[T]:
    """Iterable that gives the defaylt muted progress bar for the project.

    It only logs the optionnal text.

    Args:
        iterator: Iterable of items to use the bar with.
        text: Text to log describing the current operation.

    Returns:
        Item handled by the progress bar.
    """
    # log text immediately
    if text:
        logger.info(text)

    # create null progress bar
    with progressbar.NullBar(*args, **kwargs) as progress:
        for item in progress(iterator):
            yield item
