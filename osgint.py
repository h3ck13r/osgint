import argparse
import asyncio
import json
import os
import sys
from abc import ABC, abstractmethod

import aiohttp

version_number = "2.0.0"

banner = f"""\x1b[0;33m
 .d88888b.                    d8b          888
d88P" "Y88b                   Y8P          888
888     888                                888
888     888 .d8888b   .d88b.  888 88888b.  888888
888     888 88K      d88P"88b 888 888 "88b 888
888     888 "Y8888b. 888  888 888 888  888 888
Y88b. .d88P      X88 Y88b 888 888 888  888 Y88b.
 "Y88888P"   88888P'  "Y88888 888 888  888  "Y888
                          888  \x1b[1;33mv{version_number}\x1b[0;33m
                     Y8b d88P
                      "Y88P"
\x1b[2;0;0mBy h3ck13r\x1b[0;33m | \x1b[0;1mhttps://github.com/h3ck13r/\x1b[0m
"""


class Formatter(ABC):
    @abstractmethod
    def format_result(self, data):
        pass


class TextFormatter(Formatter):
    def format_result(self, data):
        return str(data)


class JSONFormatter(Formatter):
    def format_result(self, data):
        return json.dumps(data, sort_keys=True, indent=4)


# class XMLFormatter(Formatter):
# class YAMLFormatter(Formatter)


class Output(ABC):
    @abstractmethod
    def output_result(self, data):
        pass


class StdoutOutput(Output):
    def output_result(self, data):
        print(data)


class FileOutput(Output):
    def __init__(self, filename):
        self.filename = filename

    def output_result(self, data):
        with open(self.filename, "w") as f:
            f.write(data)


# class DatabaseOutput(Output)


class HTTPSession:
    def __init__(self, token):
        self.session = None
        self.token = token

    async def __aenter__(self):
        self.session = aiohttp.ClientSession(headers={"Authorization": f"Bearer {self.token}"})
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        await self.session.close()


class DataCollector:
    def __init__(self, session, formatter, output):

        self.formatter = formatter
        self.formatted_data = None
        self.output = output
        self.session = session
        self.user_info = []

    async def get_info_from_username(self, username):
        # Get general info from username logic here
        pass

    async def get_repos_from_username(self, username):
        # Get repos from username logic here
        pass

    async def get_emails_from_username(self, username):
        # Get emails from username logic here
        pass

    async def get_pkeys_from_username(self, username):
        # Get public keys from username logic here
        pass

    async def full_scan(self, username):
        self.user_info = await asyncio.gather(
            self.get_info_from_username(username),
            self.get_repos_from_username(username),
            self.get_emails_from_username(username),
            self.get_pkeys_from_username(username)
        )

        all_data = {
            "info": self.user_info[0],
            "repos": self.user_info[1],
            "emails": self.user_info[2],
            "pkeys": self.user_info[3]
        }

        self.finalize(all_data)

    def finalize(self, data):
        self.formatted_data = self.formatter.format_result(data)
        self.output.output_result(self.formatted_data)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog=sys.argv[0], description="OSINT python tool for Github")
    parser.add_argument(
        "-u",
        "--username",
        action="extend",
        nargs="+",
        help="Github username of the account to search for",
    )
    parser.add_argument("--json", action="store_true", help="Return a JSON formatted output")
    parser.add_argument("--file", action="store_true", help="Write output to a file")
    args = parser.parse_args()

    return args


async def run_osgint(args):
    formatter = JSONFormatter() if args.json else TextFormatter()
    output = FileOutput(args.file) if args.file else StdoutOutput()

    async with HTTPSession(os.environ["GITHUB_TOKEN"]) as session:
        collector = DataCollector(session, formatter, output)
        if args.username:
            try:
                await collector.full_scan(args.username)
            except Exception as exc:
                print(exc)


if __name__ == "__main__":
    print(banner)
    args = parse_args()
    asyncio.run(run_osgint(args))
