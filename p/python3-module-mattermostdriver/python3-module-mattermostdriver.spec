%define pypi_name mattermostdriver

Name: python3-module-mattermostdriver
Version: 7.3.2
Release: alt1

Summary: Python driver for the Mattermost API v4

License: MIT
Group: Development/Python3
URL: https://github.com/Vaelor/python-mattermost-driver
# Source-url: https://github.com/Vaelor/python-mattermost-driver/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Patch: mattermostdriver-client-tls.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-requests python3-module-websockets

%description
Python interface to the Mattermost API v4, providing REST API endpoints and
websocket event handling.

%prep
%setup
%patch -p1

%build
%pyproject_build

%install
%pyproject_install

%check
PYTHONPATH=src python3 -c 'from mattermostdriver import Driver; Driver({"url": "localhost", "token": "offline"})'

%files
%doc README.rst LICENSE
%python3_sitelibdir/mattermostdriver/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 7.3.2-alt1
- initial build for Sisyphus

