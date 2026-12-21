%define pypi_name cslavonic
%define commit 54c69019f7c5ed7fd91a992c8b6e5c0900368d49

%def_with check

Name: python3-module-cslavonic
Version: 0.7.3
Release: alt1

Summary: Utilities for working with Church Slavonic language

License: MIT
Group: Development/Python3
URL: https://github.com/pgmmpk/cslavonic
# PyPI provides only a wheel; the archive is the commit the 0.7.3 wheel is built from
# Source-url: https://github.com/pgmmpk/cslavonic/archive/%commit.tar.gz
Source: %name-%version.tar

BuildArch: noarch
BuildRequires(pre): rpm-build-python3 rpm-macros-pyproject
BuildRequires: rpm-build-pyproject
BuildRequires: python3-module-setuptools python3-module-wheel
%if_with check
BuildRequires: python3-module-pytest
%endif

%description
Python library for working with Church Slavonic texts: expanding titlo
abbreviations, parsing and formatting Church Slavonic numerals, converting
legacy UCS-encoded texts to Unicode, normalization and tokenization,
and Church calendar computations.

%package -n cslavonic-utils
Summary: Command-line tools for working with Church Slavonic texts
Group: Text tools
Requires: %name = %EVR

%description -n cslavonic-utils
Command-line tools from the cslavonic library:
cu_reencode converts legacy UCS-encoded texts to Unicode,
cu_normalize normalizes Church Slavonic Unicode text,
cu_codechart prints a code chart of a font.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install
rm -v %buildroot%python3_sitelibdir/%pypi_name/test_*.py

%check
%pyproject_run_pytest -ra

%files
%doc README.md NUMBERS.md
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%files -n cslavonic-utils
%_bindir/cu_codechart
%_bindir/cu_normalize
%_bindir/cu_reencode

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 0.7.3-alt1
- initial build for ALT Sisyphus

