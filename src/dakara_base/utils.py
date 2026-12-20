"""Utils helper module.

This module regroups diverse helper functions.

The `truncate_message` function truncates a string if its width is langer than a
certain limit:

>>> string = "Lorem ipsum dolot sit amet."
>>> truncate_message(string, limit=15)
'Lorem ipsum...'

It was initialy designed to cut Django responses during development, as some
internal errors could make the server to respond by a very long HTML message,
polluting the logs.

The `create_url` is an URL creator build on top of the furl module. It is
typically designed to take a server config and forge an URL from it, wether the
URL is explicitally defined, or its components are individually defined, such
as host, port, etc.:

>>> config = {
...     "address": "www.example.com:8080",
...     "ssl": True,
...     "path": "api/",
... }
>>> create_url(**config)
'https://www.example.com:8080/api/'
"""

from typing import Any

from furl import furl

from dakara_base.exceptions import DakaraError


def truncate_message(message: str, limit: int = 100, position: str = "end") -> str:
    """Display the first characters of a message.

    The message is truncated using ellipsis and stripped to avoid blank spaces
    before the ellipsis.

    Args:
        message: Message to truncate.
        limit: Maximum size of the message.
        position: Where to put the ellipsis. If "middle", the ellipsis are at
            the middle of the message. If "begin", the ellipsis are at the
            begining of the message. Any other value defaults to ellipsis at
            the end of the message.

    Returns:
        Truncated message.
    """
    assert limit > 3, "Limit too short"

    message = message.strip()
    if len(message) <= limit:
        return message

    if position == "begin":
        return f"...{message[3 - limit:].strip()}"

    if position == "middle":
        limit_half = int((limit - 3) * 0.5)

        # if the string contains an even number of characters, make the lower
        # half 1 character larger
        correction = 0
        if limit_half * 2 < limit - 3:
            correction = 1

        lower = message[: limit_half + correction].strip()
        upper = message[-limit_half:].strip()
        return f"{lower}...{upper}"

    # default to end
    return f"{message[:limit - 3].strip()}..."


def create_url(
    url: str | None = None,
    address: str | None = None,
    host: str | None = None,
    port: int | str | None = None,
    path: str | None = None,
    ssl: bool = False,
    scheme_no_ssl: str = "http",
    scheme_ssl: str = "https",
    **kwargs: Any,
) -> str:
    """Create an URL from arguments.

    If `url` is given, the function returns it with `path` appended. If no
    `host` is given, `host` and `port` are extracted from `address` with the
    `host:port` format.  If `ssl` is given and True, `scheme_ssl` is used,
    otherewise `scheme_no_ssl` is used.  If `path` is given, it is appended to
    the URL.

    Args:
        url: Direct URL.
        address (str): Host, or host and port.
        host: Host.
        port: Port.
        path: Path appended to the URL.
        ssl: Use a secured URL or not.
        scheme_no_ssl: Scheme used if `ssl` is false.
        scheme_ssl: Scheme used if `ssl` is true.
        Any other argument is ignored.

    Returns:
        URL string.

    Raises:
        URLParameterError: If `scheme` or `host` cannot be defined, or if the
            parameters are invalid to `furl.furl`.
    """
    # setting URL directly
    if url is not None:
        full_url = furl(url)

        if path is not None:
            full_url = full_url.add(path=path)

        new_url = full_url.url
        assert new_url is not None

        return new_url

    # getting host and port indirectly from address
    if not host:
        # try to separete host and port if they are both given in
        # address key in the form host:port
        address_str = address or ""
        try:
            host, port = address_str.split(":")

        except ValueError:
            host = address_str

    # getting scheme
    if ssl:
        scheme = scheme_ssl

    else:
        scheme = scheme_no_ssl

    # check mandatory arguments are given
    if not (scheme and host):
        raise URLParameterError(
            "Unable to set mandatory arguments for URL in server config, please check "
            "'url', 'address', 'host', 'port' and/or 'ssl'"
        )

    # combine the arguments
    try:
        new_url = furl(scheme=scheme, host=host, port=port, path=path).url
        assert new_url is not None

        return new_url

    except ValueError as error:
        raise URLParameterError(
            "Error when setting URL in server config: {}".format(error)
        ) from error


class URLParameterError(DakaraError, ValueError):
    """Error raised when server parameters are unproperly set."""


def strtobool(input_value: str, default: bool = False) -> bool:
    """Convert a string representation of truth to true or false.

    True values are `y`, `yes`; false values are `n`, `no`.
    Returns `default` if `input_value` is anything else.

    Args:
        input_value: String representing a boolean.
        default: Default boolean return value.

    Returns:
        Boolean value represented by `input_value`.
    """
    input_value = input_value.lower()

    if input_value in ("y", "yes"):
        return True

    if input_value in ("n", "no"):
        return False

    return default
