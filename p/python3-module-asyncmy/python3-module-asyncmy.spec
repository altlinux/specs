%define _unpackaged_files_terminate_build 1
%define pypi_name asyncmy
%define mod_name asyncmy

# tests require running mysqld, so they are disabled
%def_without check

Name: python3-module-%pypi_name
Version: 0.3.0
Release: alt1

Summary: A fast asyncio MySQL/MariaDB driver with replication protocol support
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/asyncmy/
Vcs: https://github.com/long2ice/asyncmy

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_without_autodiscovery
%pyproject_configure_with_check_deps pep735 test
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
asyncmy is a fast asyncio MySQL/MariaDB driver, which reuse most of pymysql
and aiomysql but rewrite core protocol with cython to speedup.

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run -- pytest -vra --import-mode append tests

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Wed Dec 16 2026 Anton Zhukharev <ancieg@altlinux.org> 0.3.0-alt1
- Updated to 0.3.0 (fixes CVE-2025-65896).

* Fri Feb 20 2026 Anton Zhukharev <ancieg@altlinux.org> 0.2.11-alt1
- Updated to 0.2.11.

* Tue Feb 04 2025 Anton Zhukharev <ancieg@altlinux.org> 0.2.10-alt1
- Updated to 0.2.10.

* Mon Jan 13 2025 Stanislav Levin <slev@altlinux.org> 0.2.9-alt2
- Fixed FTBFS (poetry-core 2.0).

* Sun Dec 31 2023 Anton Zhukharev <ancieg@altlinux.org> 0.2.9-alt1
- Updated to 0.2.9.

* Tue Aug 15 2023 Daniel Zagaynov <kotopesutility@altlinux.org> 0.2.8-alt1
- Updated to upstream 0.2.8

* Thu Mar 02 2023 Grigory Ustinov <grenka@altlinux.org> 0.2.5-alt3
- Fixed build with python3.11.

* Wed Sep 14 2022 Stanislav Levin <slev@altlinux.org> 0.2.5-alt2
- NMU: Fixed FTBFS (poetry-core 1.1.0).

* Sun Aug 14 2022 Anton Zhukharev <ancieg@altlinux.org> 0.2.5-alt1
- initial build for Sisyphus
