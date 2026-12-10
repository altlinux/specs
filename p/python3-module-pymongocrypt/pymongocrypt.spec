%define _unpackaged_files_terminate_build 1
%define pypi_name pymongocrypt

%def_without check

Name: python3-module-%pypi_name
Version: 1.21.4
Release: alt1
Summary: Python bindings for libmongocrypt
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/pymongocrypt
BuildArch: noarch
Source: %pypi_name-%version.tar

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling
BuildRequires: python3-module-hatch-requirements-txt
%if_with check
BuildRequires: python3-module-pytest
BuildRequires: python3-module-cffi
BuildRequires: python3-module-bson
BuildRequires: python3-module-cryptography
BuildRequires: python3-module-httpx
BuildRequires: python3-module-respx
%endif

%description
Python wrapper library for libmongocrypt that supports client side encryption in drivers. 

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -v

%files
%doc README.*
%python3_sitelibdir/%pypi_name
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Thu Dec 10 2026 Anton Vyatkin <toni@altlinux.org> 1.21.4-alt1
- new version 1.21.4

* Fri Nov 13 2026 Anton Vyatkin <toni@altlinux.org> 1.21.3-alt1
- new version 1.21.3

* Fri Oct 16 2026 Anton Vyatkin <toni@altlinux.org> 1.21.2-alt1
- new version 1.21.2

* Tue Oct 13 2026 Anton Vyatkin <toni@altlinux.org> 1.20.0-alt1
- new version 1.20.0

* Wed Sep 09 2026 Anton Vyatkin <toni@altlinux.org> 1.19.0-alt1
- new version 1.19.0

* Fri Jun 05 2026 Anton Vyatkin <toni@altlinux.org> 1.18.1-alt1
- new version 1.18.1

* Wed May 20 2026 Anton Vyatkin <toni@altlinux.org> 1.18.0-alt1
- new version 1.18.0

* Thu Nov 20 2025 Anton Vyatkin <toni@altlinux.org> 1.17.0-alt1
- new version 1.17.0

* Sun Oct 19 2025 Anton Vyatkin <toni@altlinux.org> 1.16.0-alt1
- new version 1.16.0

* Tue Sep 09 2025 Anton Vyatkin <toni@altlinux.org> 1.15.1-alt1
- new version 1.15.1

* Wed Jun 04 2025 Anton Vyatkin <toni@altlinux.org> 1.14.1-alt1
- new version 1.14.1

* Mon May 12 2025 Anton Vyatkin <toni@altlinux.org> 1.14.0-alt1
- new version 1.14.0

* Thu Apr 03 2025 Anton Vyatkin <toni@altlinux.org> 1.13.0-alt1
- new version 1.13.0

* Thu Jan 09 2025 Anton Vyatkin <toni@altlinux.org> 1.12.2-alt1
- new version 1.12.2

* Thu Dec 12 2024 Anton Vyatkin <toni@altlinux.org> 1.11.0-alt1
- Initial build for Sisyphus.
