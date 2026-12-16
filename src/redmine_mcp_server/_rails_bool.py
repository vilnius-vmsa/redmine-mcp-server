"""Read a JSON value the way Rails casts it to a boolean.

Redmine runs on Rails, which casts boolean attributes and flags such as
``_destroy`` with ``ActiveModel::Type::Boolean``: nil and blank become nil, a
value in ``FALSE_VALUES`` becomes false, and everything else becomes true.
``FALSE_VALUES`` is a Ruby Set, matched with ``eql?``, so Integer ``0`` is
false but Float ``0.0`` is true. Python equality treats ``0.0``, ``-0.0`` and
``0`` as the same value, so this compares types as well as values.
"""

from typing import Any

_FALSE_STRINGS = frozenset({"0", "f", "F", "false", "FALSE", "off", "OFF"})


def rails_true(value: Any) -> bool:
    """Whether Rails reads ``value``, as decoded from JSON, as true."""
    if value is None or value is False:
        return False
    if type(value) is int:
        return value != 0
    if type(value) is str:
        return value != "" and value not in _FALSE_STRINGS
    return True
