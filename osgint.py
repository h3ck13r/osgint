import argparse
import asyncio
import json
import os
import sys
from abc import ABC, abstractmethod

import aiohttp

from src.config import banner, user_info_keys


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
        self.client = None
        self.token = token

    async def __aenter__(self):
        self.client = aiohttp.ClientSession(
            headers={"Authorization": f"Bearer {self.token}", "X-GitHub-Api-Version": "2022-11-28"}
        )
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        await self.client.close()


class DataCollector:
    def __init__(self, session, formatter, output):
        self.formatter = formatter
        self.formatted_data = None
        self.output = output
        self.session = session
        self.user_info = []

    async def get_info_from_username(self, user):
        async with self.session.client.get(f"https://api.github.com/users/{user}") as resp:
            resp = await resp.json()
            filtered_resp = dict(resp)
            for key in resp:
                if key not in user_info_keys:
                    del filtered_resp[key]

        return filtered_resp

    async def get_repos_from_username(self, user):
        # Get repos from user logic here
        pass

    async def get_emails_from_username(self, user):
        # Get emails from user logic here
        pass

    async def get_pkeys_from_username(self, user):
        # Get public keys from user logic here
        pass

    async def full_scan(self, usernames):
        for user in usernames:
            self.user_info = await asyncio.gather(
                self.get_info_from_username(user),
                self.get_repos_from_username(user),
                self.get_emails_from_username(user),
                self.get_pkeys_from_username(user),
            )
            all_data = {
                "info": self.user_info[0],
                "repos": self.user_info[1],
                "emails": self.user_info[2],
                "pkeys": self.user_info[3],
            }

            self.finalize(all_data)

    def finalize(self, data):
        self.formatted_data = self.formatter.format_result(data)
        self.output.output_result(self.formatted_data)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog=sys.argv[0], description="OSINT python tool for Github")
    parser.add_argument(
        "-u",
        "--usernames",
        action="extend",
        nargs="+",
        help="Github username(s) of the account(s) to search for",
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
        if args.usernames:
            await collector.full_scan(args.usernames)


if __name__ == "__main__":
    print(banner)
    args = parse_args()
    try:
        asyncio.run(run_osgint(args))
    except Exception as exc:
        print(exc)
