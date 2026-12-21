%define _unpackaged_files_terminate_build 1
%define oname trytond_party

Name: python3-module-%oname
Version: 8.2.3
Release: alt1

Summary: Tryton module with parties and addresses
License: GPL-3
Group: Development/Python3
Url: https://pypi.python.org/pypi/trytond_party/

Source0: %oname-%version.tar
BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling
BuildRequires: python3-module-hatch-tryton

%description
The party module of the Tryton application platform.

%package tests
Summary: Tests for %oname
Group: Development/Python3
Requires: %name = %EVR

%description tests
The party module of the Tryton application platform.

This package contains tests for %oname.

%prep
%setup -q -n %{oname}-%{version}

%build
%pyproject_build

%install
%pyproject_install

%files
%doc COPYRIGHT LICENSE
%python3_sitelibdir/*
%exclude %python3_sitelibdir/*/*/*/tests

%files tests
%python3_sitelibdir/*/*/*/tests


%changelog
* Mon Dec 21 2026 Anton Vyatkin <toni@altlinux.org> 8.2.3-alt1
- new version 8.2.3

* Wed Dec 09 2026 Anton Vyatkin <toni@altlinux.org> 8.2.2-alt1
- new version 8.2.2

* Wed Dec 02 2026 Anton Vyatkin <toni@altlinux.org> 8.2.1-alt1
- new version 8.2.1

* Tue Jul 28 2026 Nikita Panov <nexxy@altlinux.org> 8.0.2-alt1
- version updated to 8.0.2

* Thu Apr 23 2026 Nikita Panov <nexxy@altlinux.org> 8.0.0-alt1
- version updated to 8.0.0

* Thu Feb 12 2026 Nikita Panov <nexxy@altlinux.org> 7.8.2-alt1
- version updated to 7.8.2

* Mon Jan 26 2026 Nikita Panov <nexxy@altlinux.org> 7.8.1-alt1
- version updated to 7.8.1

* Tue Dec 16 2025 Nikita Panov <nexxy@altlinux.org> 7.8.0-alt1
- version updated to 7.8.0

* Wed Apr 30 2025 Anton Vyatkin <toni@altlinux.org> 7.6.0-alt1
- version updated to 7.6.0

* Mon Feb 17 2025 Anton Vyatkin <toni@altlinux.org> 7.4.1-alt1
- version updated to 7.4.1

* Wed Jan 15 2025 Anton Vyatkin <toni@altlinux.org> 7.4.0-alt1
- version updated to 7.4.0

* Fri Mar 25 2022 Danil Shein <dshein@altlinux.org> 6.2.0-alt1
- Version updated to 6.2.0

* Tue Mar 31 2020 Andrey Bychkov <mrdrew@altlinux.org> 5.4.0-alt1
- Version updated to 5.4.0.

* Fri Oct 18 2019 Andrey Bychkov <mrdrew@altlinux.org> 5.2.1-alt1
- Version updated to 5.2.1
- disable python2, enable python3

* Fri Feb 02 2018 Stanislav Levin <slev@altlinux.org> 3.4.0-alt1.1
- (NMU) Fix Requires and BuildRequires to python-setuptools

* Tue Oct 21 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 3.4.0-alt1
- Initial build for Sisyphus

