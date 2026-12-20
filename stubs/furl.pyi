from typing import Self, type_check_only

@type_check_only
class furl:
    url: str | None = None
    path: str | None = None
    scheme: str | None = None
    host: str | None = None
    port: str | int | None = None

    def __init__(
        self,
        url: str | None = None,
        path: str | None = None,
        scheme: str | None = None,
        host: str | None = None,
        port: str | int | None = None,
    ) -> None: ...
    def add(
        self,
        path: list[str] | str | None = None,
        framgment_path: list[str] | str | None = None,
        fragment_args: dict[str, str] | None = None,
        query_params: dict[str, str] | None = None,
    ) -> Self: ...
