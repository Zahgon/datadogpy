# Unless explicitly stated otherwise all files in this repository are licensed under the BSD-3-Clause License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2015-Present Datadog, Inc
# stdlib
import argparse
import datetime
import time
import re
import sys
import json

# 3p
from typing import Any, Dict, Optional

# datadog
from datadog import api
from datadog.dogshell.common import report_errors, report_warnings


time_pat = re.compile(r"(?P<delta>[0-9]*\.?[0-9]+)(?P<unit>[mhd])")


def prettyprint_event(event):
    # type: (Dict[str, Any]) -> None
    pass


def print_event(event):
    # type: (Dict[str, Any]) -> None
    pass


def prettyprint_event_details(event):
    # type: (Dict[str, Any]) -> None
    pass


def print_event_details(event):
    # type: (Dict[str, Any]) -> None
    pass


def parse_time(timestring):
    # type: (Optional[str]) -> int
    pass


class EventClient(object):
    @classmethod
    def setup_parser(cls, subparsers):
        # type: (argparse._SubParsersAction[argparse.ArgumentParser]) -> None
        parser = subparsers.add_parser("event", help="Post events, get event details," " and view the event stream.")
        verb_parsers = parser.add_subparsers(title="Verbs", dest="verb")
        verb_parsers.required = True

        post_parser = verb_parsers.add_parser("post", help="Post events.")
        post_parser.add_argument("title", help="event title")
        post_parser.add_argument(
            "--date_happened",
            type=int,
            help="POSIX timestamp" " when the event occurred. if unset defaults to the current time.",
        )
        post_parser.add_argument("--handle", help="user to post as. if unset, submits " "as the generic API user.")
        post_parser.add_argument("--priority", help='"normal" or "low". defaults to "normal"', default="normal")
        post_parser.add_argument(
            "--related_event_id", help="event to post as a child of." " if unset, posts a top-level event"
        )
        post_parser.add_argument("--tags", help="comma separated list of tags")
        post_parser.add_argument("--host", help="related host (default to the local host name)", default="")
        post_parser.add_argument(
            "--no_host", help="no host is associated with the event" " (overrides --host))", action="store_true"
        )
        post_parser.add_argument("--device", help="related device (e.g. eth0, /dev/sda1)")
        post_parser.add_argument("--aggregation_key", help="key to aggregate the event with")
        post_parser.add_argument("--type", help="type of event, e.g. nagios, jenkins, etc.")
        post_parser.add_argument("--alert_type", help='"error", "warning", "info" or "success". defaults to "info"')
        post_parser.add_argument("message", help="event message body. " "if unset, reads from stdin.", nargs="?")
        post_parser.set_defaults(func=cls._post)

        show_parser = verb_parsers.add_parser("show", help="Show event details.")
        show_parser.add_argument("event_id", help="event to show")
        show_parser.set_defaults(func=cls._show)

        stream_parser = verb_parsers.add_parser(
            "stream",
            help="Retrieve events from the Event Stream",
            description="Stream start and end times can be specified as either a POSIX"
            " timestamp (e.g. the output of `date +%s`) or as a period of"
            " time in the past (e.g. '5m', '6h', '3d').",
        )
        stream_parser.add_argument("start", help="start date for the stream request")
        stream_parser.add_argument("end", help="end date for the stream request " "(defaults to 'now')", nargs="?")
        stream_parser.add_argument("--priority", help="filter by priority." " 'normal' or 'low'. defaults to 'normal'")
        stream_parser.add_argument("--sources", help="comma separated list of sources to filter by")
        stream_parser.add_argument("--tags", help="comma separated list of tags to filter by")
        stream_parser.set_defaults(func=cls._stream)

    @classmethod
    def _post(cls, args):
        # type: (argparse.Namespace) -> None
        """
        Post an event.
        """
        pass

    @classmethod
    def _show(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _stream(cls, args):
        # type: (argparse.Namespace) -> None
        pass
