%define _unpackaged_files_terminate_build 1
%define pypi_name mariadb
%define mod_name mariadb

# requires running mariadb dbms
%def_without check

Name: python3-module-%pypi_name
Version: 1.1.15
Release: alt1

Summary: MariaDB Connector/Python
License: LGPL-2.1-or-later
Group: Development/Python3
Url: https://pypi.org/project/mariadb/
Vcs: https://github.com/mariadb-corporation/mariadb-connector-python

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_without_autodiscovery
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
BuildRequires: libmariadb-devel

%description
MariaDB Connector/Python enables python programs to access MariaDB and
MySQL databases, using an API which is compliant with the Python
DB API 2.0 (PEP-249). It is written in C and uses MariaDB Connector/C
client library for client server communication.

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_unittest discover -v testing

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Wed Dec 23 2026 Anton Zhukharev <ancieg@altlinux.org> 1.1.15-alt1
- Updated to 1.1.15.

* Tue Oct 28 2025 Anton Zhukharev <ancieg@altlinux.org> 1.1.14-alt1
- Updated to 1.1.14.

* Wed Jul 16 2025 Anton Zhukharev <ancieg@altlinux.org> 1.1.13-alt1
- Updated to 1.1.13.

* Tue Feb 18 2025 Anton Zhukharev <ancieg@altlinux.org> 1.1.12-alt1
- Updated to 1.1.12.

* Wed Dec 18 2024 Anton Zhukharev <ancieg@altlinux.org> 1.1.11-alt1
- Updated to 1.1.11.

* Fri Feb 09 2024 Anton Zhukharev <ancieg@altlinux.org> 1.1.10-alt1
- Updated to 1.1.10.

* Wed Dec 27 2023 Anton Zhukharev <ancieg@altlinux.org> 1.1.9-alt1
- Updated to 1.1.9.
- Distributed under LGPL-2.1-or-later license.

* Fri Oct 13 2023 Anton Zhukharev <ancieg@altlinux.org> 1.1.8-alt1
- Updated to 1.1.8.

* Thu Jul 20 2023 Anton Zhukharev <ancieg@altlinux.org> 1.1.7-alt1
- Updated to 1.1.7.

* Sun Jun 18 2023 Anton Zhukharev <ancieg@altlinux.org> 1.1.6-alt1
- Initial build for ALT Sisyphus.
