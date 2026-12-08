%define modname price-parser
%define pypi_name price_parser
%def_enable check

Name: python3-module-%modname
Version: 0.5.1
Release: alt1

Summary: Extract price amount and currency symbol from a raw text string
License: BSD-3-Clause
Group: Development/Python3
Url: https://pypi.org/project/price-parser/

Vcs: https://github.com/scrapinghub/price-parser.git

Source: https://github.com/scrapinghub/price-parser/archive/%version/%modname-%version.tar.gz

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(hatchling)
%{?_enable_check:BuildRequires: python3(pytest)
BuildRequires: python3(attrs)}

%description
price-parser is a Python library for extracting price amount and
currency symbol from raw text strings across different locales and
formatting styles.

%prep
%setup -n %modname-%version

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%python3_sitelibdir_noarch/%pypi_name/
%python3_sitelibdir_noarch/%{pyproject_distinfo %pypi_name}/
%doc README* LICENSE* CHANGES*

%changelog
* Fri Nov 27 2026 Yuri N. Sedunov <aris@altlinux.org> 0.5.1-alt1
- first build for Sisyphus



