%define pypi_name apischema

Name: python3-module-apischema
Version: 0.19.0
Release: alt1

Summary: JSON serialization and schema generation using Python typing

License: MIT
Group: Development/Python3
URL: https://github.com/wyfo/apischema
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar
Source1: check-apischema.py
Patch0: 0002-Fix-type-hint-resolution-on-Python-3.14.patch
Patch1: 0003-Drop-unused-private-graphql-core-types.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-graphql-core

%description
Apischema provides JSON serialization, deserialization, validation, JSON
Schema generation and GraphQL support based on standard Python type hints
and dataclasses.

%prep
%setup
%patch0 -p1
%patch1 -p1

%build
# Use the supported pure-Python implementation instead of optional C extensions.
export NO_EXTENSION=1
%pyproject_build

%install
%pyproject_install

%check
# PyPI does not ship upstream's test suite; exercise the installed wheel.
%pyproject_run -- python3 %SOURCE1

%files
%doc README.md LICENSE.txt
%python3_sitelibdir/apischema/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Wed Dec 09 2026 Vitaly Lipatov <lav@altlinux.ru> 0.19.0-alt1
- initial build for ALT Sisyphus.

