# Changelog

<!---
## 0.0.1 - 1970-01-01

### Added

- New stuff.

### Changed

- Changed stuff.

### Deprecated

- Deprecated stuff.

### Removed

- Removed stuff.

### Fixed

- Fixed stuff.

### Security

- Security related fix.
-->

## Unreleased

## 3.0.1 - 2026-12-20

### Added

- Improved type hints.

## 3.0.0 - 2026-11-29

### Added

- Added type hints.
- Added function `assert_worker_no_errors` for tests, in `safe_workers.testing`.
- `safe_workers.WorkerSafeTimer.timer` can be set with `safe_workers.WorkerSafeTimer.set_timer`.
- `safe_workers.WorkerSafeThread.thread` can be set with `safe_workers.WorkerSafeThread.set_thread`.
- Support Python 3.14 and 3.15.

### Changed

- `config.Config.load_file` now accepts a filename as its first argument and a directory path as its optional second argument. The filename is joined with the directory to form the path of the config file to load. If the directory is not given, it defaults to the Dakara user config directory.
- `config.create_logger` does not accept the `wrap` argument anymore for allowing progress bars to not break on logging. Wrapping of logging and standard error is now done at the level of the progress bar itself automatically.
- `safe_workers.WorkerSafeTimer.timer` is now unset by default, instead of being set with an unusuable timer.
- `safe_workers.WorkerSafeThread.thread` is now unset by default, instead of being set with an unusuable thread.
- `utils.truncate_message` can now truncate at the begining and at the middle of a message.

### Removed

- Dropped Python 3.10.

## 2.3.0 - 2026-08-12

- Update dependencies.

## 2.2.0 - 2026-04-05

### Removed

- Dropped Python 3.9.

## 2.1.0 - 2025-03-06

### Removed

- Dropped Python 3.8.

## 2.0.1 - 2024-10-28

### Fixed

- Incorrect parameter passed to `pathlib.Path.mkdir`.

## 2.0.0 - 2024-10-28

### Added

- Support Python 3.12 and 3.13.

### Changed

- Paths are now `pathlib.Path` objects.
- `directory.directories` is now a `platformdirs.PlatformDirs` object.

### Removed

- Dropped Python 3.7 support.
- The `directory.AppDirsPath` class does not exist anymore.

## 1.4.2 - 2022-11-19

### Added

- Support Python 3.11.

## 1.4.1 - 2022-04-25

### Fixed

- Fixed custom decorators hiding functions docstrings.

## 1.4.0 - 2022-03-27

### Added

- `config.Config` object to store config.
  Config can be loaded from a file (once).
  When accessing a value, it is first searched in environment variables, then in stored values.
- Methods that add a message to a raised exception can be generated from `exceptions.generate_exception_handler`.
- All exceptions of the program can be caught in `__main__.py` with `exceptions.handle_all_exceptions`.
- Application directories are available with the object `directory.directories`.
- Mac OS support.

### Changed

- `config.load_config` was integrated in `config.Config` as method `load_file`.
  Its different actions were divided:
  - Loading the config file: `config.Config.load_file`;
  - Checking mandatory keys: `config.Config.check_mandatory_keys`; and
  - Setting debug mode: `config.Config.set_debug`.
- Checking the validity of parameters of `HTTPClient` is now done in the `load` method.

### Removed

- Dropped Python 3.5 and 3.6 support.

## 1.3.0 - 2021-04-10

### Changed

- Endpoint for HTTP client authenticated is stored in `dakara_base.http_client.HTTPClient.AUTHENTICATE_ENDPOINT` and can be edited.
  Default value was updated to `accounts/login/`.

### Removed

- Removed module `resources_manager`.
  Use the standard `importlib.resources` instead.

## 1.2.0 - 2019-11-10

### Added

- You can now specify custom log format and log level in `dakara_base.config.create_logger` with arguments `custom_log_format` and `custom_log_level`.
- Access to and create user-level stored Dakara config files with `dakara_base.config.get_config_file` and `dakara_base.config.create_config_file`.

### Changed

- `progress_bar`: the progress bar now displays percentage.

### Fixed

- `progress_bar`: When an exception was raised within a progress bar, it would prevent to stop the capture of stderr, leading to hide any further log entry.

## 1.1.0 - 2019-09-16

### Added

* `progress_bar`: a collection of progress bars.

### Fixed

* Add `safe_workers` in the readme.

## 1.0.1 - 2019-09-08

### Fixed

- Fixed a bug when dealing with a HTTP route that does not have a content.

## 1.0.0 - 2019-07-20

Initial release.

### Added

* `config`: a configuration helper that can load an YAML file and manage loggers;
* `exceptions`: a base class for exceptions;
* `http_client`: an HTTP client dedicated to be used with an API;
* `resources_manager`: a helper for retreiving static files with module-like naming;
* `utils`: other various helpers;
* `websocket_client`: a Websocket client.
