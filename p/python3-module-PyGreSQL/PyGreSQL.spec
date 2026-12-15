%define _unpackaged_files_terminate_build 1
%define pypi_name PyGreSQL
%def_with check

Name: python3-module-%pypi_name
Version: 6.3.0
Release: alt1

Summary: PyGreSQL is a Python module that interfaces to a PostgreSQL database
License: PostgreSQL
Group: Development/Python3
Url: https://pypi.org/project/PyGreSQL/
Vcs: https://github.com/PyGreSQL/PyGreSQL

Source0: %name-%version.tar
Patch: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-pyproject >= 0.3.0
BuildRequires: rpm-build-pyproject
BuildRequires: libpq-devel
%if_with check
BuildRequires: python3-module-pytest
BuildRequires: python3-module-pytest-timeout
BuildRequires: postgresql18-server
%endif
%pyproject_configure_pypi_package

%description
It wraps the lower level C API library libpq to
allow easy use of the powerful PostgreSQL features from Python.

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
# creating test postgresql database
mkdir -pv db
pushd db
initdb -D .
pg_ctl -D . -l logfile start
createdb test
psql -l
popd

# Don't append current directory to sys.path to
# avoid 'ModuleNotFoundError' error, because
# the package has modules which need compiling.
%pyproject_run -- pytest --session-timeout=600 -vra ./tests --import-mode=append

%files
%python3_sitelibdir/pg
%python3_sitelibdir/pgdb
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Mon Dec 14 2026 Alexandr Shashkin <dutyrok@altlinux.org> 6.3.0-alt1
- Updated to 6.3.0.

* Tue Sep 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 6.2.3-alt1
- updated from 6.1.0 to 6.2.3

* Thu Oct 02 2025 Alexei Takaseev <taf@altlinux.org> 6.1.0-alt2
- NMU: Change BR libpq5-devel -> libpq-devel

* Mon May 05 2025 Stanislav Levin <slev@altlinux.org> 6.1.0-alt1.1
- NMU: fixed FTBFS (setuptools 75.8.1)

* Tue Feb 11 2025 Alexei Takaseev <taf@altlinux.org> 6.1.0-alt1
- 6.1.0
- Use postgresql17-server for tests

* Sun Sep 29 2024 Alexei Takaseev <taf@altlinux.org> 6.0.1-alt1.1
- Fix build with PostgreSQL 17

* Thu May 16 2024 Ajrat Makhmutov <rauty@altlinux.org> 6.0.1-alt1
- New version.

* Sat Feb 24 2024 Ajrat Makhmutov <rauty@altlinux.org> 6.0-alt1
- First build for ALT.
