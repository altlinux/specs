%define oname lxml-html-clean
%define pypi_name lxml_html_clean

%def_with check

Name:    python3-module-%oname
Version: 0.4.9
Release: alt1

Summary: Separate project for HTML cleaning functionalities copied from lxml.html.clean.

License: BSD-3-Clause
Group:   Development/Python3
URL:     https://pypi.org/project/lxml-html-clean
VCS:     https://github.com/fedora-python/lxml_html_clean

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel

%if_with check
BuildRequires: python3-module-lxml
%endif

BuildArch: noarch

Source: %name-%version.tar

%description
This project was initially a part of lxml. Because HTML cleaner is designed as
blocklist-based, many reports about possible security vulnerabilities were filed
for lxml and that make the project problematic for security-sensitive environments.
Therefore we decided to extract the problematic part to a separate project.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_unittest

%files
%doc LICENSE.txt *.md
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Fri Dec 25 2026 Anton Vyatkin <toni@altlinux.org> 0.4.9-alt1
- New version 0.4.9.
- Fixes:
  + GHSA-qgr5-rrvv-9mx2.
  + GHSA-v93c-8m8x-93pv.

* Mon Dec 21 2026 Anton Vyatkin <toni@altlinux.org> 0.4.8-alt1
- New version 0.4.8.

* Sat Dec 12 2026 Anton Vyatkin <toni@altlinux.org> 0.4.7-alt1
- New version 0.4.7 (Fixes: CVE-2026-141555, CVE-2026-141556, CVE-2026-49825).

* Fri Feb 27 2026 Grigory Ustinov <grenka@altlinux.org> 0.4.4-alt1
- Automatically updated to 0.4.4.

* Wed Oct 22 2025 Grigory Ustinov <grenka@altlinux.org> 0.4.3-alt1
- Automatically updated to 0.4.3.

* Fri Apr 11 2025 Grigory Ustinov <grenka@altlinux.org> 0.4.2-alt1
- Automatically updated to 0.4.2.

* Fri Nov 15 2024 Grigory Ustinov <grenka@altlinux.org> 0.4.1-alt1
- Automatically updated to 0.4.1.

* Thu Oct 10 2024 Grigory Ustinov <grenka@altlinux.org> 0.3.1-alt1
- Automatically updated to 0.3.1.

* Wed Sep 25 2024 Grigory Ustinov <grenka@altlinux.org> 0.2.2-alt1
- Automatically updated to 0.2.2.

* Tue Jul 30 2024 Grigory Ustinov <grenka@altlinux.org> 0.2.0-alt1
- Automatically updated to 0.2.0.

* Fri Apr 05 2024 Grigory Ustinov <grenka@altlinux.org> 0.1.1-alt1
- Automatically updated to 0.1.1.

* Mon Apr 01 2024 Grigory Ustinov <grenka@altlinux.org> 0.1.0-alt1
- Initial build for Sisyphus.
