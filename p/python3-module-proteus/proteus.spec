%define _unpackaged_files_terminate_build 1
%define oname proteus

%def_with bootstrap
%def_with check

Name: python3-module-%oname
Version: 8.2.0
Release: alt1

Summary: Library to access Tryton server as a client
License: GPL-3
Group: Development/Python3
Url: https://pypi.org/project/proteus/

Source: %name-%version.tar
BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling
BuildRequires: python3-module-hatch-tryton
%if_with check
BuildRequires: python3-modules-sqlite3
BuildRequires: python3-module-pytest
BuildRequires: python3-module-trytond-tests
BuildRequires: python3-module-pwdlib
BuildRequires: python3-module-argon2-cffi
BuildRequires: python3-module-pydot
%endif

%if_without bootstrap
Requires: python3-module-trytond python3-module-trytond_party
%endif

%description
A library to access Tryton's models like a client.

%package tests
Summary: Tests for %oname
Group: Development/Python3
Requires: %name = %EVR
%if_with bootstrap
%add_python3_req_skip trytond.tests.test_tryton
%endif

%description tests
A library to access Tryton's models like a client.

This package contains tests for %oname.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -v

%files
%doc
%python3_sitelibdir/*
%exclude %python3_sitelibdir/*/tests

%files tests
%python3_sitelibdir/*/tests


%changelog
* Wed Dec 02 2026 Anton Vyatkin <toni@altlinux.org> 8.2.0-alt1
- new version 8.2.0

* Wed Aug 12 2026 Anton Vyatkin <toni@altlinux.org> 8.0.0-alt1
- new version 8.0.0

* Wed Dec 24 2025 Anton Vyatkin <toni@altlinux.org> 7.8.0-alt1
- Version updated to 7.8.0.

* Fri Sep 05 2025 Anton Vyatkin <toni@altlinux.org> 7.6.1-alt1
- Version updated to 7.6.1.

* Wed Apr 30 2025 Anton Vyatkin <toni@altlinux.org> 7.6.0-alt1
- Version updated to 7.6.0.

* Wed Jan 15 2025 Anton Vyatkin <toni@altlinux.org> 7.4.1-alt1
- Version updated to 7.4.1.

* Fri Mar 25 2022 Danil Shein <dshein@altlinux.org> 6.2.2-alt1
- Version updated to 6.2.2
- fix FTBS

* Tue Mar 31 2020 Andrey Bychkov <mrdrew@altlinux.org> 5.4.1-alt1
- Version updated to 5.4.1.

* Tue Oct 22 2019 Andrey Bychkov <mrdrew@altlinux.org> 5.2.1-alt2
- enable bootstrap requires, enable tests

* Fri Oct 18 2019 Andrey Bychkov <mrdrew@altlinux.org> 5.2.1-alt1
- Version updated to 5.2.1
- disable python2, enable python3

* Fri Feb 02 2018 Stanislav Levin <slev@altlinux.org> 4.4.0-alt1.1
- (NMU) Fix Requires and BuildRequires to python-setuptools

* Wed Aug 09 2017 Aleksei Nikiforov <darktemplar@altlinux.org> 4.4.0-alt1
- Updated to upstream release 4.4.0.

* Tue Oct 21 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 3.4.0-alt1
- Initial build for Sisyphus

