%define _unpackaged_files_terminate_build 1
%define pypi_name asyncpg
%define mod_name asyncpg

%def_with check

Name: python3-module-%pypi_name
Version: 0.32.0
Release: alt2

Summary: A fast PostgreSQL Database Client Library for Python/asyncio
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/asyncpg/
Vcs: https://github.com/MagicStack/asyncpg

Source0: %name-%version.tar
Source1: %name-%version-pgproto.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
%if_with check
BuildRequires: libpq-devel
BuildRequires: postgresql19-server
BuildRequires: postgresql19-contrib
%endif

%description
asyncpg is a database interface library designed specifically for PostgreSQL
and Python/asyncio. asyncpg is an efficient, clean implementation of PostgreSQL
server binary protocol for use with Python's asyncio framework.

asyncpg requires Python 3.9 or later and is supported for PostgreSQL
versions 9.5 to 19. Older PostgreSQL versions or other databases implementing
the PostgreSQL protocol may work, but are not being actively tested.

%prep
%setup -a1
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install
rm -rv %buildroot%python3_sitelibdir/%mod_name/_testbase/

%check
export PYTHONSAFEPATH=1
%pyproject_run_pytest -vra \
    --deselect tests/test_connect.py::TestGssAuthentication::test_auth_gssapi_bad_user \
    --deselect tests/test_connect.py::TestGssAuthentication::test_auth_gssapi_ok \
    --deselect tests/test_pool.py::TestPoolReconnectWithTargetSessionAttrs::test_full_reconnect_on_node_change_role

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Mon Dec 28 2026 Anton Zhukharev <ancieg@altlinux.org> 0.32.0-alt2
- Disabled flaky tests.

* Sun Dec 06 2026 Anton Zhukharev <ancieg@altlinux.org> 0.32.0-alt1
- Updated to 0.32.0.

* Mon Mar 23 2026 Anton Zhukharev <ancieg@altlinux.org> 0.31.0-alt1
- Updated to 0.31.0.

* Thu Oct 02 2025 Alexei Takaseev <taf@altlinux.org> 0.30.0-alt1.9.g5b14653.1
- NMU: Change BR libpq5-devel -> libpq-devel

* Mon Jun 23 2025 Anton Zhukharev <ancieg@altlinux.org> 0.30.0-alt1.9.g5b14653
- Updated to 5b14653 (fixes FTBFS).

* Mon Oct 21 2024 Anton Zhukharev <ancieg@altlinux.org> 0.30.0-alt1
- Updated to 0.30.0.

* Tue Dec 19 2023 Anton Zhukharev <ancieg@altlinux.org> 0.29.0-alt2
- Fixed building with cython>3.

* Tue Nov 07 2023 Anton Zhukharev <ancieg@altlinux.org> 0.29.0-alt1
- Updated to 0.29.0.

* Mon Jul 24 2023 Anton Zhukharev <ancieg@altlinux.org> 0.28.0-alt1
- Updated to 0.28.0.

* Sat May 06 2023 Anton Zhukharev <ancieg@altlinux.org> 0.27.0-alt1
- New version.

* Sun Aug 07 2022 Anton Zhukharev <ancieg@altlinux.org> 0.26.0-alt1
- initial build for Sisyphus
