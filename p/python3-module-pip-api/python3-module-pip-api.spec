%define pypi_name pip-api

Name: python3-module-pip-api
Version: 0.0.35
Release: alt1

Summary: An unofficial, importable pip API

License: Apache-2.0
Group: Development/Python3
Url: https://github.com/di/pip-api
# Source-url: https://github.com/di/pip-api/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Patch0: pip-api-system-deps.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-pytest python3-module-pretend
BuildRequires: python3-module-pip python3-module-packaging
BuildRequires: python3-module-packaging-legacy python3-module-tomli
# pip is invoked as a subprocess; Python import dependency discovery cannot see it.
Requires: /usr/bin/pip3

%description
An unofficial, importable pip API.

%prep
%setup
%patch0 -p1
rm -r pip_api/_vendor

%build
%pyproject_build

%install
%pyproject_install

%check
# The remaining tests bootstrap venvs and download pip from PyPI.
%pyproject_run_pytest tests/test_parse_requirements.py tests/test_hash.py

%files
%doc README* LICENSE
%python3_sitelibdir/pip_api/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Fri Dec 04 2026 Vitaly Lipatov <lav@altlinux.ru> 0.0.35-alt1
- initial build for ALT Linux.

