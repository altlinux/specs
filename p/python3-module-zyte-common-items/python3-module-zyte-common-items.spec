%define modname zyte-common-items
%define pypi_name zyte_common_items

# can be enabled after building w3lib-2.6.0
%def_disable check

Name: python3-module-%modname
Version: 0.31.0
Release: alt1

Summary: Standard item definitions for Zyte's web scraping stack
License: BSD-3-Clause
Group: Development/Python3
Url: https://pypi.org/project/zyte-common-items/

Vcs: https://github.com/zytedata/zyte-common-items.git

Source: https://github.com/zytedata/zyte-common-items/archive/%version/%modname-%version.tar.gz

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(hatchling)
%{?_enable_check:BuildRequires: python3(pytest)
BuildRequires: python3(attrs)
BuildRequires: python3(web_poet)
BuildRequires: python3(url_matcher)
BuildRequires: python3(w3lib)
BuildRequires: python3(packaging)
BuildRequires: python3(parsel)}

%description
zyte-common-items provides standard data item classes (such as Product,
Article, BusinessPlace, JobPosting, and others) and page object base
classes for Zyte's web scraping ecosystem (web-poet and Scrapy).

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
* Fri Nov 27 2026 Yuri N. Sedunov <aris@altlinux.org> 0.31.0-alt1
- first build for Sisyphus



