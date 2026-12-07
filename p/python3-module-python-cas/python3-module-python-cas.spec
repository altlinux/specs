%define pypi_name python-cas

Name: python3-module-python-cas
Version: 1.6.0
Release: alt1

Summary: Python utilities to implement Central Authentication Service protocol

License: MIT
Group: Development/Python3
URL: https://github.com/python-cas/python-cas
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar

BuildArch: noarch
BuildRequires: rpm-build-pyproject rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel python3-module-pytest
BuildRequires: python3-module-requests python3-module-lxml python3-module-six

%description
Python utilities to implement Central Authentication Service protocol.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%{__python3} -m pytest -q

%files
%python3_sitelibdir/cas.py
%python3_sitelibdir/__pycache__/cas.*
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sat Oct 31 2026 Vitaly Lipatov <lav@altlinux.ru> 1.6.0-alt1
- initial build for ALT Sisyphus
