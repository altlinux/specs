%define modname web-poet
%define pypi_name web_poet
# can be anabled after zyte_common_items build
# and fixed https://bugzilla.altlinux.org/61824
%def_disable check

Name: python3-module-%modname
Version: 0.25.0
Release: alt1

Summary: Web Poet - a declarative web page parsing library for Python
License: BSD-3-Clause
Group: Development/Python3
Url: https://pypi.org/project/web-poet/

Vcs: https://github.com/scrapinghub/web-poet.git

Source: https://pypi.io/packages/source/w/%pypi_name/%pypi_name-%version.tar.gz

BuildArch: noarch

Requires: python3-module-niquests
%filter_from_requires /python3(niquests) < 0/d

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(hatchling)
%{?_enable_check:BuildRequires: python3(pytest) python3(pytest_asyncio)
BuildRequires: python3(attrs) python3(parsel) python3(url_matcher)
BuildRequires: python3(multidict) python3(w3lib) python3(async_lru)
BuildRequires: python3(itemadapter) python3(andi) python3(dateutil)
BuildRequires: python3(time_machine) python3(packaging)
BuildRequires: python3(zyte_common_items)
BuildRequires: python3(lxml_html_clean)}

%description
Web Poet is a library for declaratively describing web page parsers.
It allows defining the page structure using dataclasses and automatically
extracting data via CSS/XPath selectors.

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
# https://bugzilla.altlinux.org/61824
mkdir -p .tld_cache
export TLDEXTRACT_CACHE=$PWD/.tld_cache
%pyproject_run_pytest

%files
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Wed Dec 09 2026 Yuri N. Sedunov <aris@altlinux.org> 0.25.0-alt1
- 0.25.0

* Fri Nov 06 2026 Yuri N. Sedunov <aris@altlinux.org> 0.24.1-alt1
- first build for Sisyphus


