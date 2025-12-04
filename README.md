# OSGINT

## Description

Based on [project](https://github.com/hippiiee/osgint) by hippiiee, significantly modified and maintained by h3ck13r. The original project is no longer actively maintained.

---
Many Github REST API endpoints require authentication or return additional information if you are authenticated. Additionally, you can make more requests per hour when you are authenticated.

learn more here: https://docs.github.com/en/rest/authentication/authenticating-to-the-rest-api

! If you do not provide a token for github API, you will be rate limitted **extremely quickly**. !

"The primary rate limit for unauthenticated requests is 60 requests per hour."
"You can use a personal access token to make API requests. Additionally, you can authorize a GitHub App or OAuth app, which can then make API requests on your behalf.

All of these requests count towards your personal rate limit of 5,000 requests per hour. "
---

## Original Features
  - [ ] Find email from github username.
  - [ ] Find information about a profile.
  - [ ] Find github username from an email.

## New Features
  - [x] Introduce clean and maintainable code.
  - [x] Use dependency injection and separation of concerns.
  - [x] Utilize concurrency and python's async.

## Requirements

```bash
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt

export GITHUB_TOKEN="<YOUR_TOKEN_HERE>"
```
## Usage

```
$ python3 osgint.py -h


 .d88888b.                    d8b          888
d88P" "Y88b                   Y8P          888
888     888                                888
888     888 .d8888b   .d88b.  888 88888b.  888888
888     888 88K      d88P"88b 888 888 "88b 888
888     888 "Y8888b. 888  888 888 888  888 888
Y88b. .d88P      X88 Y88b 888 888 888  888 Y88b.
 "Y88888P"   88888P'  "Y88888 888 888  888  "Y888
                          888  v2.0.0
                     Y8b d88P
                      "Y88P"
By h3ck13r | https://github.com/h3ck13r/

usage: osgint.py [-h] [-u USERNAME] [-e EMAIL] [-i INPUT] [--json]

options:
  -h, --help            show this help message and exit
  -u USERNAME, --username USERNAME
                        Github username of the account to search for (default: None)
  --json                Return a json output (default: False)
```
## Example output
### username
```bash
$ python3 osgint.py -u hippiiee
[+] login : hippiiee
[+] id : 41185722
[+] avatar_url : https://avatars.githubusercontent.com/u/41185722?v=4
[+] name : Hippie
[+] blog : https://hippie.cat
[+] bio : Hi !
[+] public_repos : 10
[+] public_gists : 0
[+] followers : 8
[+] following : 9
[+] created_at : 2018-07-13T08:28:00Z
[+] updated_at : 2022-08-21T13:11:36Z
[+] public_gists : https://gist.github.com/hippiiee
[+] GPG_keys : https://github.com/hippiiee.gpg
[+] GPG_key_id : 27cbb171ff857c58
[+] email : hquere@e3r4p3.42.fr hippolyte.q@gmail.com
```

```json
$ python3 osgint.py -u hippiiee --json
{
    "GPG_key_id": "27cbb171ff857c58",
    "GPG_keys": "https://github.com/hippiiee.gpg",
    "avatar_url": "https://avatars.githubusercontent.com/u/41185722?v=4",
    "bio": "Hi !",
    "blog": "https://hippie.cat",
    "created_at": "2018-07-13T08:28:00Z",
    "email": [
        "hquere@e3r4p3.42.fr",
        "hippolyte.q@gmail.com"
    ],
    "followers": 8,
    "following": 9,
    "id": 41185722,
    "login": "hippiiee",
    "name": "Hippie",
    "public_gists": "https://gist.github.com/hippiiee",
    "public_repos": 10,
    "updated_at": "2022-08-21T13:11:36Z"
}
```

*Project inspired from original [OSGINT](https://github.com/hippiiee/osgint/)*
*Project inspired from [Zen](https://github.com/s0md3v/Zen)*
