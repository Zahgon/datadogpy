# Unless explicitly stated otherwise all files in this repository are licensed under the BSD-3-Clause License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2015-Present Datadog, Inc
from datetime import datetime, timedelta
from argparse import ArgumentTypeError
import json
import re
import time
from typing import Callable, List, Optional, Set, Union, TypeVar

from datadog.util.format import force_to_epoch_seconds

T = TypeVar("T")


def comma_list(list_str, item_func=None):
    # type: (str, Optional[Callable[[str], Union[T, str]]]) -> List[Union[T, str]]
    pass


def comma_set(list_str, item_func=None):
    # type: (str, Optional[Callable[[str], Union[T, str]]]) -> Set[Union[T, str]]
    pass


def comma_list_or_empty(list_str):
    # type: (Optional[str]) -> List[str]
    pass


def list_of_ints(int_csv):
    # type: (Optional[str]) -> List[int]
    pass


def list_of_ints_and_strs(csv):
    # type: (str) -> List[Union[int, str]]
    pass


def set_of_ints(int_csv):
    # type: (Optional[str]) -> Set[int]
    pass


class DateParsingError(Exception):
    """Thrown if parse_date exhausts all possible parsings of a string"""


_date_fieldre = re.compile(r"(\d+)\s?(\w+) (ago|ahead)")


def _midnight():
    # type: () -> datetime
    """Truncate a date to midnight. Default to UTC midnight today."""
    pass


def parse_date_as_epoch_timestamp(date_str):
    # type: (str) -> datetime
    pass


def _parse_date_noop_formatter(d):
    # type: (datetime) -> datetime
    """NOOP - only here for pylint"""
    pass


def parse_date(date_str, to_epoch_ts=False):
    # type: (Union[str, datetime, time.struct_time], bool) -> datetime
    pass
