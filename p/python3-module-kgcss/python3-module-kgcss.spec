%define pypi_name kgcss

Name: python3-module-kgcss
Version: 1.4.1
Release: alt1

Summary: Fast CSS parsing, serialization and selector matching

License: BSD-3-Clause
Group: Development/Python3
URL: https://github.com/kovidgoyal/kgcss
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar

# the C backend breaks on 32-bit (OverflowError on any CSS); the only user, calibre, is not built there
ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3 python3-devel >= 3.14
BuildRequires: python3-module-setuptools >= 77 python3-module-wheel
BuildRequires: python3-module-pytest python3-module-hypothesis python3-module-lxml

%description
kgcss is a CSS library with a C backend. It provides tokenizing, parsing,
a mutable object model, serialization, selector matching, media queries,
colors, fonts and shorthand properties.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc README.md LICENSE
%python3_sitelibdir/kgcss/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 1.4.1-alt1
- initial build for ALT Linux.
- ExcludeArch: %%ix86 (the C backend fails all tests on 32-bit).

