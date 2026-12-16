"""rails_true must agree with ActiveModel::Type::Boolean, value for value."""

import pytest

from redmine_mcp_server._rails_bool import rails_true

# Each expectation was checked against Rails' cast: FALSE_VALUES is a Ruby
# Set matched with eql?, so Integer 0 is false and Float 0.0 is true.
RAILS_FALSE = [None, False, 0, "", "0", "f", "F", "false", "FALSE", "off", "OFF"]
RAILS_TRUE = [
    True,
    1,
    -1,
    0.0,
    -0.0,
    0.5,
    "1",
    "true",
    "False",
    "Off",
    "no",
    " false",
    [],
    {},
    [0],
]


@pytest.mark.parametrize("value", RAILS_FALSE)
def test_rails_false_values(value):
    assert rails_true(value) is False


@pytest.mark.parametrize("value", RAILS_TRUE)
def test_everything_else_is_true(value):
    assert rails_true(value) is True
