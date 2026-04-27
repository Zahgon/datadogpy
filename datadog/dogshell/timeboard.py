# Unless explicitly stated otherwise all files in this repository are licensed under the BSD-3-Clause License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2015-Present Datadog, Inc
# stdlib
import json
import os.path
import platform
import sys
import webbrowser

# 3p
import argparse
from typing import Dict, List, Optional, Union

# datadog
from datadog import api
from datadog.dogshell.common import report_errors, report_warnings, print_err
from datadog.util.format import pretty_json
from datetime import datetime


class TimeboardClient(object):
    @classmethod
    def setup_parser(cls, subparsers):
        # type: (argparse._SubParsersAction[argparse.ArgumentParser]) -> None
        parser = subparsers.add_parser("timeboard", help="Create, edit, and delete timeboards")
        parser.add_argument(
            "--string_ids",
            action="store_true",
            dest="string_ids",
            help="Represent timeboard IDs as strings instead of ints in JSON",
        )

        verb_parsers = parser.add_subparsers(title="Verbs", dest="verb")
        verb_parsers.required = True

        post_parser = verb_parsers.add_parser("post", help="Create timeboards")
        post_parser.add_argument("title", help="title for the new timeboard")
        post_parser.add_argument("description", help="short description of the timeboard")
        post_parser.add_argument(
            "graphs", help="graph definitions as a JSON string. if unset," " reads from stdin.", nargs="?"
        )
        post_parser.add_argument(
            "--template_variables",
            type=_template_variables,
            default=[],
            help="a json list of template variable dicts, e.g. "
            "[{'name': 'host', 'prefix': 'host', "
            "'default': 'host:my-host'}]'",
        )

        post_parser.set_defaults(func=cls._post)

        update_parser = verb_parsers.add_parser("update", help="Update existing timeboards")
        update_parser.add_argument("timeboard_id", help="timeboard to replace" " with the new definition")
        update_parser.add_argument("title", help="new title for the timeboard")
        update_parser.add_argument("description", help="short description of the timeboard")
        update_parser.add_argument(
            "graphs", help="graph definitions as a JSON string." " if unset, reads from stdin", nargs="?"
        )
        update_parser.add_argument(
            "--template_variables",
            type=_template_variables,
            default=[],
            help="a json list of template variable dicts, e.g. "
            "[{'name': 'host', 'prefix': 'host', "
            "'default': 'host:my-host'}]'",
        )
        update_parser.set_defaults(func=cls._update)

        show_parser = verb_parsers.add_parser("show", help="Show a timeboard definition")
        show_parser.add_argument("timeboard_id", help="timeboard to show")
        show_parser.set_defaults(func=cls._show)

        show_all_parser = verb_parsers.add_parser("show_all", help="Show a list of all timeboards")
        show_all_parser.set_defaults(func=cls._show_all)

        pull_parser = verb_parsers.add_parser("pull", help="Pull a timeboard on the server" " into a local file")
        pull_parser.add_argument("timeboard_id", help="ID of timeboard to pull")
        pull_parser.add_argument("filename", help="file to pull timeboard into")
        pull_parser.set_defaults(func=cls._pull)

        pull_all_parser = verb_parsers.add_parser("pull_all", help="Pull all timeboards" " into files in a directory")
        pull_all_parser.add_argument("pull_dir", help="directory to pull timeboards into")
        pull_all_parser.set_defaults(func=cls._pull_all)

        push_parser = verb_parsers.add_parser(
            "push", help="Push updates to timeboards" " from local files to the server"
        )
        push_parser.add_argument(
            "--append_auto_text",
            action="store_true",
            dest="append_auto_text",
            help="When pushing to the server, appends filename"
            " and timestamp to the end of the timeboard description",
        )
        push_parser.add_argument(
            "file", help="timeboard files to push to the server", nargs="+", type=argparse.FileType("r")
        )
        push_parser.set_defaults(func=cls._push)

        new_file_parser = verb_parsers.add_parser(
            "new_file", help="Create a new timeboard" " and put its contents in a file"
        )
        new_file_parser.add_argument("filename", help="name of file to create with empty timeboard")
        new_file_parser.add_argument(
            "graphs", help="graph definitions as a JSON string." " if unset, reads from stdin.", nargs="?"
        )
        new_file_parser.set_defaults(func=cls._new_file)

        web_view_parser = verb_parsers.add_parser("web_view", help="View the timeboard in a web browser")
        web_view_parser.add_argument("file", help="timeboard file", type=argparse.FileType("r"))
        web_view_parser.set_defaults(func=cls._web_view)

        delete_parser = verb_parsers.add_parser("delete", help="Delete timeboards")
        delete_parser.add_argument("timeboard_id", help="timeboard to delete")
        delete_parser.set_defaults(func=cls._delete)

    @classmethod
    def _pull(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _pull_all(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _new_file(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _write_dash_to_file(cls, dash_id, filename, timeout, format="raw", string_ids=False):
        # type: (Union[str, int], str, int, str, bool) -> None
        pass

    @classmethod
    def _push(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _post(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _update(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _show(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _show_all(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _delete(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _web_view(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _escape(cls, s):
        # type: (Optional[str]) -> str
        pass


def _template_variables(tpl_var_input):
    # type: (str) -> Union[List[str], List[Dict[str, str]]]
    pass
