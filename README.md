# Michi Log

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Version](https://img.shields.io/badge/version-0.1.0-green)
![Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)

**Michi Log** is a lightweight, zero-dependency Python library for logging, exception handling, and application diagnostics.

It provides a simple and reusable approach to logging and error tracking, eliminating repetitive boilerplate code across Python projects.

## Features

- Automatic log directory creation.
- Date-based log file naming.
- Configurable logging levels.
- Custom log directories.
- Duplicate handler prevention.
- Custom exception handling.
- Automatic error file and line identification.
- Zero external runtime dependencies.

## Installation

Install directly from GitHub:

```bash
pip install git+https://github.com/volneyserio/michi-log.git
```

Alternatively, install from source:

```bash
git clone https://github.com/volneyserio/michi-log.git
cd michi-log
pip install .
```

## Quick Start

```python
from michi_log import get_logger, CustomException

logger = get_logger(__name__)

logger.info("Application started")

try:
    result = 10 / 0

except Exception as e:
    logger.error(CustomException("Operation failed", e))
```

## Logging

Michi Log supports standard Python logging levels:

```python
from michi_log import get_logger

logger = get_logger(__name__)

logger.debug("Debug message")
logger.info("Information message")
logger.warning("Warning message")
logger.error("Error message")
logger.critical("Critical error")
```

The default logging level is `INFO`.

### Custom Configuration

```python
import logging
from michi_log import get_logger

logger = get_logger(
    name=__name__,
    logs_dir="application_logs",
    level=logging.DEBUG
)

logger.debug("Debug message")
```

### Log Output

Log files are automatically created based on the logger initialization date:

```text
logs/
└── log_YYYY-MM-DD.log
```

Example output:

```text
2026-12-05 10:00:00 - INFO - Application started
2026-12-05 10:00:01 - WARNING - Warning message
2026-12-05 10:00:02 - ERROR - Operation failed
```

## Exception Handling

The `CustomException` class provides detailed error messages, including the original exception, source file, and line number.

```python
from michi_log import CustomException

try:
    result = 10 / 0

except Exception as e:
    raise CustomException("Division failed", e) from e
```

Example output:

```text
Division failed | Error: division by zero | File: main.py | Line: 4
```

## API Reference

### get_logger

```python
get_logger(
    name: str,
    logs_dir: str = "logs",
    level: int = logging.INFO
) -> logging.Logger
```

| Parameter | Description | Default |
|---|---|---|
| name | Logger identifier | Required |
| logs_dir | Log output directory | logs |
| level | Minimum logging level | logging.INFO |

### CustomException

```python
CustomException(
    message: str,
    error_detail: Exception | None = None
)
```

| Parameter | Description |
|---|---|
| message | Custom error message |
| error_detail | Original exception object |

## Project Structure

```text
michi-log/
├── src/
│   └── michi_log/
│       ├── __init__.py
│       ├── logger.py
│       └── exceptions.py
├── pyproject.toml
└── README.md
```

## Development

Install the package in editable mode:

```bash
pip install -e .
```

## Updating

To install the latest version directly from GitHub:

```bash
pip install --upgrade git+https://github.com/volneyserio/michi-log.git
```

## Requirements

- Python 3.10 or higher.
- No external runtime dependencies.

## Limitations

- Automatic daily log rotation is not currently supported.
- Sensitive information is not automatically removed from log messages.
- Existing logger handlers are reused when requesting a logger with the same name.

## Roadmap

- [x] File-based logging.
- [x] Custom exception handling.
- [x] Configurable logging levels.
- [x] Custom log directories.
- [ ] Colored terminal logging.
- [ ] Automatic log rotation.
- [ ] Structured JSON logging.
- [ ] Execution time tracking.
- [ ] Sensitive data masking.
- [ ] PyPI distribution.

## Contributing

Contributions, bug reports, and feature requests are welcome.

## Author

Developed by [João Volney](https://github.com/volneyserio).