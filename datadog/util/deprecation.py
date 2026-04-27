# Unless explicitly stated otherwise all files in this repository are licensed under the BSD-3-Clause License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2015-Present Datadog, Inc

import warnings
from functools import wraps
from typing import Any, Callable


def deprecated(message):
    # type: (str) -> Callable[[Callable[..., Any]], Callable[..., Any]]
    pass
