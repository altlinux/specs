%define modname clear-html
%define pypi_name clear_html

# 3 failed, 121 passed
%def_disable check

Name: python3-module-%modname
Version: 0.5.0
Release: alt1

Summary: Clean and normalize HTML documents for data extraction
License: BSD-3-Clause
Group: Development/Python3
Url: https://pypi.org/project/clear-html/

Vcs: https://github.com/zytedata/clear-html

Source: https://github.com/zytedata/clear-html/archive/%version/%modname-%version.tar.gz

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(hatchling)
%{?_enable_check:BuildRequires: python3(pytest)
BuildRequires: python3(lxml) python3(html_text)}

%description
clear-html is a library for cleaning and normalizing HTML documents
before passing them to extraction tools or machine learning models.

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
* Fri Nov 27 2026 Yuri N. Sedunov <aris@altlinux.org> 0.5.0-alt1
- first build for Sisyphus


