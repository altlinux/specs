%define modname zyte-parsers
%define pypi_name zyte_parsers
%def_enable check

Name: python3-module-%modname
Version: 0.6.0
Release: alt1

Summary: Collection of parsers for web data extraction
License: BSD-3-Clause
Group: Development/Python3
Url: https://pypi.org/project/zyte-parsers/

Vcs: https://github.com/zytedata/zyte-parsers.git

Source: https://github.com/zytedata/zyte-parsers/archive/%version/%modname-%version.tar.gz

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(hatchling)
%{?_enable_check:BuildRequires: python3(pytest)
BuildRequires: python3(lxml)
BuildRequires: python3(parsel)
BuildRequires: python3(w3lib)
BuildRequires: python3(clear_html)
BuildRequires: python3(html_text)
BuildRequires: python3(lxml_html_clean)
BuildRequires: python3(price_parser)
BuildRequires: python3(gtin.validator)
BuildRequires: python3(stdnum)}

%description
zyte-parsers is a collection of parsers for extracting structured data
(such as prices, breadcrumbs, articles, and products) from web pages.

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
%doc README* LICENSE*

%changelog
* Fri Nov 27 2026 Yuri N. Sedunov <aris@altlinux.org> 0.6.0-alt1
- first build for Sisyphus


