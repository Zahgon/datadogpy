# Unless explicitly stated otherwise all files in this repository are licensed under the BSD-3-Clause License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2015-Present Datadog, Inc
# stdlib
import argparse
import json
import sys

# datadog
from datadog import api
from datadog.dogshell.common import report_errors, report_warnings


class CommentClient(object):
    @classmethod
    def setup_parser(cls, subparsers):
        # type: (argparse._SubParsersAction[argparse.ArgumentParser]) -> None
        parser = subparsers.add_parser("comment", help="Post, update, and delete comments.")

        verb_parsers = parser.add_subparsers(title="Verbs", dest="verb")
        verb_parsers.required = True

        post_parser = verb_parsers.add_parser("post", help="Post comments.")
        post_parser.add_argument("handle", help="handle to post as.")
        post_parser.add_argument("comment", help="comment message to post. if unset," " reads from stdin.", nargs="?")
        post_parser.set_defaults(func=cls._post)

        update_parser = verb_parsers.add_parser("update", help="Update existing comments.")
        update_parser.add_argument("comment_id", help="comment to update (by id)")
        update_parser.add_argument("handle", help="handle to post as.")
        update_parser.add_argument("comment", help="comment message to post." " if unset, reads from stdin.", nargs="?")
        update_parser.set_defaults(func=cls._update)

        reply_parser = verb_parsers.add_parser("reply", help="Reply to existing comments.")
        reply_parser.add_argument("comment_id", help="comment to reply to (by id)")
        reply_parser.add_argument("handle", help="handle to post as.")
        reply_parser.add_argument("comment", help="comment message to post." " if unset, reads from stdin.", nargs="?")
        reply_parser.set_defaults(func=cls._reply)

        show_parser = verb_parsers.add_parser("show", help="Show comment details.")
        show_parser.add_argument("comment_id", help="comment to show")
        show_parser.set_defaults(func=cls._show)

    @classmethod
    def _post(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _update(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _reply(cls, args):
        # type: (argparse.Namespace) -> None
        pass

    @classmethod
    def _show(cls, args):
        # type: (argparse.Namespace) -> None
        pass
