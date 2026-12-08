%define modname html-text
%define pypi_name html_text
%def_enable check

Name: python3-module-%modname
Version: 0.7.1
Release: alt1

Summary: Extract text from HTML
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/html-text/

Vcs: https://github.com/zytedata/html-text.git

Source: https://github.com/zytedata/html-text/archive/%version/%modname-%version.tar.gz

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(hatchling)
%{?_enable_check:BuildRequires: python3(pytest)
BuildRequires: python3(lxml) python3(lxml_html_clean)}

%description
html-text extracts text from HTML, taking into account whitespace,
inline and block tags, and ignoring scripts, styles, and comments.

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
* Fri Nov 27 2026 Yuri N. Sedunov <aris@altlinux.org> 0.7.1-alt1
- first build for Sisyphus


