%define _unpackaged_files_terminate_build 1
%define oname dotenv
%define pypi_name python-dotenv

%def_with check

Name: python3-module-%pypi_name
Version: 1.2.4
Release: alt1
Summary: Reads the key-value pair from .env file and adds them to environment variable
License: BSD-3-Clause
Group: Development/Python
Url: https://pypi.org/project/python-dotenv/
Vcs: https://github.com/theskumar/python-dotenv
BuildArch: noarch
Source: %name-%version.tar
Provides: python3-module-%oname = %EVR
Obsoletes: python3-module-%oname < 1.0.0-alt2
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
%if_with check
BuildRequires: /dev/pts
BuildRequires: /proc
%endif

%description
Reads the key-value pair from .env file and adds them to environment
variable. It is great for managing app settings during development
and in production using 12-factor principles.

%prep
%setup
%pyproject_setup_deps

%build
# We don't support IPython for now (requires additional dependencies)
rm -f src/dotenv/ipython.py
%pyproject_build

%install
%pyproject_install

%check
# tests/test_docs.py:
# do not execute tests for docs
%pyproject_run_pytest -vra --deselect='tests/test_docs.py'

%files
%_bindir/%oname
%python3_sitelibdir/%oname/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Tue Nov 24 2026 Stanislav Levin <slev@altlinux.org> 1.2.4-alt1
- 1.2.2 -> 1.2.4

* Wed May 27 2026 Vladimir Didenko <cow@altlinux.org> 1.2.2-alt2
- update pyproject deps file

* Tue May 26 2026 Vladimir Didenko <cow@altlinux.org> 1.2.2-alt1
- new version

* Thu Nov 27 2025 Vladimir Didenko <cow@altlinux.org> 1.2.1-alt1
- new version

* Thu Jun 26 2025 Vladimir Didenko <cow@altlinux.org> 1.1.1-alt1
- new version

* Thu Apr 17 2025 Vladimir Didenko <cow@altlinux.org> 1.1.0-alt1
- new version

* Tue Jan 30 2024 Vladimir Didenko <cow@altlinux.org> 1.0.1-alt1
- new version

* Wed Aug 09 2023 Alexandr Shashkin <dutyrok@altlinux.org> 1.0.0-alt3
- enabled the tests

* Mon Jul 31 2023 Vladimir Didenko <cow@altlinux.org> 1.0.0-alt2
- rename package to use PyPI name
- incorporate changes from Alexander Shashkin (dutyrok@)

* Mon Mar 20 2023 Vladimir Didenko <cow@altlinux.org> 1.0.0-alt1
- new version

* Tue Feb 14 2023 Vladimir Didenko <cow@altlinux.org> 0.21.1-alt1
- new version

* Mon Sep 5 2022 Vladimir Didenko <cow@altlinux.org> 0.21.0-alt1
- new version

* Tue Mar 29 2022 Vladimir Didenko <cow@altlinux.org> 0.20.0-alt1
- new version

* Mon Dec 6 2021 Vladimir Didenko <cow@altlinux.org> 0.19.2-alt1
- new version

* Fri Jul 30 2021 Vladimir Didenko <cow@altlinux.org> 0.19.0-alt1
- new version

* Wed May 26 2021 Vladimir Didenko <cow@altlinux.org> 0.17.1-alt1
- new version

* Mon Apr 12 2021 Vladimir Didenko <cow@altlinux.org> 0.17.0-alt1
- new version

* Mon Dec 21 2020 Vladimir Didenko <cow@altlinux.org> 0.15.0-alt1
- new version

* Fri Jul 3 2020 Vladimir Didenko <cow@altlinux.org> 0.14.0-alt1
- new version

* Wed Mar 11 2020 Vladimir Didenko <cow@altlinux.org> 0.12.0-alt1
- initial build for Sisyphus
