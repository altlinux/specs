%define pypi_name slack-bolt
%define mod_name slack_bolt

%def_with check

Name: python3-module-%pypi_name
Version: 1.31.2
Release: alt1

Summary: Framework to build Slack apps in Python

License: MIT
Group: Development/Python3
Url: https://github.com/slackapi/bolt-python

# Source-url: https://github.com/slackapi/bolt-python/archive/v%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3(setuptools)
BuildRequires: python3(wheel)
%if_with check
BuildRequires: python3(slack_sdk) python3(aiohttp) python3(websockets) python3(websocket)
BuildRequires: python3(pytest) python3(pytest_asyncio)
# web frameworks supported by the adapters
BuildRequires: python3(asgiref) python3(django) python3(django.db.backends.sqlite3)
BuildRequires: python3(falcon) python3(fastapi) python3(flask) python3(pyramid)
BuildRequires: python3(starlette) python3(tornado)
BuildRequires: python3(boto3) python3(chalice) python3(moto)
BuildRequires: python3(sanic) python3(sanic_testing) python3(aiofiles)
%endif

# The adapters are optional: the framework is already installed
# by the application which imports its adapter.
%filter_from_requires /^python3(\(boto3\|botocore\|bottle\|chalice\|cherrypy\|django\|falcon\|fastapi\|flask\|pyramid\|sanic\|starlette\|tornado\)\(\.[^)]*\)\?)/d

%description
Bolt for Python is a framework to build Slack apps with the latest
platform features. It handles events, slash commands, shortcuts, actions,
views and other requests, verifies request signatures and implements
the OAuth installation flow.

Both synchronous (App) and asyncio based (AsyncApp) applications
are supported, over HTTP or Socket Mode. Adapters for popular web
frameworks are included, the frameworks themselves are optional.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
# not packaged: boddle (Bottle test helper), cherrypy.test
# need the network: test_authorize.py::*::test_failure (hooks.slack.com)
%pyproject_run_pytest -v \
    --ignore=tests/adapter_tests/bottle \
    --ignore=tests/adapter_tests/cherrypy \
    --deselect tests/scenario_tests/test_authorize.py::TestAuthorize::test_failure \
    --deselect tests/scenario_tests_async/test_authorize.py::TestAsyncAuthorize::test_failure

%files
%doc LICENSE README.md
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %mod_name}/

%changelog
* Sat Dec 26 2026 Vitaly Lipatov <lav@altlinux.ru> 1.31.2-alt1
- initial build for ALT Sisyphus

