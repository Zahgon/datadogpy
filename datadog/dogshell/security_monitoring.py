# Unless explicitly stated otherwise all files in this repository are licensed under the BSD-3-Clause License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2015-Present Datadog, Inc
"""
Security Monitoring client - dogshell implementation.
"""
from __future__ import print_function

import argparse
import json
import sys
from functools import wraps

from typing import Any, Callable, Dict, Optional

from datadog.dogshell.common import report_errors, report_warnings, print_err
from datadog.api.security_monitoring_rules import SecurityMonitoringRule
from datadog.api.security_monitoring_signals import SecurityMonitoringSignal
from datadog.util.format import pretty_json
from datadog import api


def api_cmd(f):
    # type: (Callable[[argparse.Namespace], Optional[Dict[str, Any]]]) -> Callable[[argparse.Namespace], int]
    """
    Decorator for security monitoring commands.
    """
    pass


class SecurityMonitoringClient(object):
    """
    SecurityMonitoring client implementing the dogshell interface.
    """

    @classmethod
    def setup_parser(cls, subparsers):
        # type: (argparse._SubParsersAction[argparse.ArgumentParser]) -> None
        """
        Set up the command line parser for security monitoring commands.
        """
        parser = subparsers.add_parser(
            "security-monitoring", help="Manage security monitoring rules and signals"
        )
        parser.add_argument(
            "--timeout",
            type=int,
            default=None,
            help="Timeout in seconds",
        )

        sub_parsers = parser.add_subparsers(title="Commands", dest="sub_command")
        sub_parsers.required = True

        # Rules commands
        rule_parser = sub_parsers.add_parser("rules", help="Manage security monitoring rules")
        rule_sub_parsers = rule_parser.add_subparsers(title="Commands", dest="rule_command")
        rule_sub_parsers.required = True

        # Rules list
        rule_list_parser = rule_sub_parsers.add_parser("list", help="List all security monitoring rules")
        rule_list_parser.add_argument(
            "--page-size", dest="page_size", type=int, help="Size for a given page. The maximum allowed value is 100"
        )
        rule_list_parser.add_argument(
            "--page-number", dest="page_number", help="Specific page number to return"
        )
        rule_list_parser.set_defaults(func=cls._show_all_rules)

        # Rules get
        rule_get_parser = rule_sub_parsers.add_parser("get", help="Get a security monitoring rule")
        rule_get_parser.add_argument("rule_id", help="Rule ID")
        rule_get_parser.set_defaults(func=cls._show_rule)

        # Rules create
        rule_create_parser = rule_sub_parsers.add_parser("create", help="Create a security monitoring rule")
        rule_create_parser.add_argument(
            "--file", "-f", dest="file", required=True, help="JSON file with rule definition"
        )
        rule_create_parser.set_defaults(func=cls._create_rule)

        # Rules update
        rule_update_parser = rule_sub_parsers.add_parser("update", help="Update a security monitoring rule")
        rule_update_parser.add_argument("rule_id", help="Rule ID")
        rule_update_parser.add_argument(
            "--file", "-f", dest="file", required=True, help="JSON file with rule definition"
        )
        rule_update_parser.set_defaults(func=cls._update_rule)

        # Rules delete
        rule_delete_parser = rule_sub_parsers.add_parser("delete", help="Delete a security monitoring rule")
        rule_delete_parser.add_argument("rule_id", help="Rule ID")
        rule_delete_parser.set_defaults(func=cls._delete_rule)

        # Signals commands
        signal_parser = sub_parsers.add_parser("signals", help="Manage security monitoring signals")
        signal_sub_parsers = signal_parser.add_subparsers(title="Commands", dest="signal_command")
        signal_sub_parsers.required = True

        # Signals list
        signal_list_parser = signal_sub_parsers.add_parser("list", help="List security monitoring signals")
        signal_list_parser.add_argument(
            "--query", dest="query", help="Query to filter signals"
        )
        signal_list_parser.add_argument(
            "--from", dest="from_time", help="From timestamp (e.g., 'now-1h', timestamp)"
        )
        signal_list_parser.add_argument(
            "--to", dest="to_time", help="To timestamp (e.g., 'now', timestamp)"
        )
        signal_list_parser.add_argument(
            "--sort", dest="sort", help="Sort order (e.g., '-timestamp')"
        )
        signal_list_parser.add_argument(
            "--page-size", dest="page_size", type=int, help="Number of results per page"
        )
        signal_list_parser.add_argument(
            "--page-cursor", dest="page_cursor", help="Cursor for pagination"
        )
        signal_list_parser.set_defaults(func=cls._list_signals)

        # Signals get
        signal_get_parser = signal_sub_parsers.add_parser("get", help="Get a security monitoring signal")
        signal_get_parser.add_argument("signal_id", help="Signal ID")
        signal_get_parser.set_defaults(func=cls._get_signal)

        # Signals change triage state
        signal_triage_parser = signal_sub_parsers.add_parser(
            "triage", help="Change triage state of security signals"
        )
        signal_triage_parser.add_argument(
            "signal_id", help="Signal ID"
        )
        signal_triage_parser.add_argument(
            "--state", dest="state", required=True, choices=["open", "archived", "under_review"],
            help="New triage state (open, archived, under_review)"
        )
        signal_triage_parser.set_defaults(func=cls._change_triage_state)

    @classmethod
    def _show_rule(cls, args):
        # type: (argparse.Namespace) -> int
        @api_cmd
        pass

    @classmethod
    def _show_all_rules(cls, args):
        # type: (argparse.Namespace) -> int
        @api_cmd
        pass

    @classmethod
    def _create_rule(cls, args):
        # type: (argparse.Namespace) -> int
        """
        Create a security monitoring rule.
        """
        pass

    @classmethod
    def _update_rule(cls, args):
        # type: (argparse.Namespace) -> int
        """
        Update a security monitoring rule.
        """
        pass

    @classmethod
    def _delete_rule(cls, args):
        # type: (argparse.Namespace) -> int
        """
        Delete a security monitoring rule.
        """
        pass

    @classmethod
    def _list_signals(cls, args):
        # type: (argparse.Namespace) -> int
        """
        List security monitoring signals.
        """
        pass

    @classmethod
    def _get_signal(cls, args):
        # type: (argparse.Namespace) -> int
        """
        Get a security monitoring signal.
        """
        pass

    @classmethod
    def _change_triage_state(cls, args):
        # type: (argparse.Namespace) -> int
        """
        Change triage state of security signals.
        """
        pass
