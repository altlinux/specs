%define _unpackaged_files_terminate_build 1
%define oname trytond_currency

Name: python3-module-%oname
Version: 8.2.0
Release: alt1

Summary: Tryton module with currencies
License: GPL-3
Group: Development/Python3
Url: https://pypi.org/project/trytond-currency/
BuildArch: noarch

Source0: %oname-%version.tar

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling
BuildRequires: python3-module-hatch-tryton

%description
The currency module of the Tryton application platform.

%package tests
Summary: Tests for %oname
Group: Development/Python3
Requires: %name = %EVR

%description tests
The currency module of the Tryton application platform.

This package contains tests for %oname.

%prep
%setup -q -n %{oname}-%{version}

%build
%pyproject_build

%install
%pyproject_install

%files
%doc COPYRIGHT LICENSE
%_bindir/*
%python3_sitelibdir/*
%exclude %python3_sitelibdir/*/*/*/tests

%files tests
%python3_sitelibdir/*/*/*/tests


%changelog
* Wed Dec 23 2026 Anton Vyatkin <toni@altlinux.org> 8.2.0-alt1
- new version 8.2.0

* Thu Apr 23 2026 Nikita Panov <nexxy@altlinux.org> 8.0.0-alt1
- new version 8.0.0

* Tue Dec 16 2025 Nikita Panov <nexxy@altlinux.org> 7.8.0-alt1
- new version 7.8.0

* Wed Apr 30 2025 Anton Vyatkin <toni@altlinux.org> 7.6.0-alt1
- new version 7.6.0

* Wed Jan 15 2025 Anton Vyatkin <toni@altlinux.org> 7.4.0-alt1
- new version 7.4.0

* Tue Aug 09 2022 Danil Shein <dshein@altlinux.org> 6.2.0-alt2
 - update homepage and license

* Fri Mar 25 2022 Danil Shein <dshein@altlinux.org> 6.2.0-alt1
- Version updated to 6.2.0

* Tue Aug 24 2021 Vitaly Lipatov <lav@altlinux.ru> 5.4.0-alt2
- s/python-module-setuptools//

* Tue Mar 31 2020 Andrey Bychkov <mrdrew@altlinux.org> 5.4.0-alt1
- Version updated to 5.4.0.

* Fri Oct 18 2019 Andrey Bychkov <mrdrew@altlinux.org> 5.2.1-alt1
- Version updated to 5.2.1

* Fri Feb 02 2018 Stanislav Levin <slev@altlinux.org> 4.2.0-alt1.1
- (NMU) Fix Requires and BuildRequires to python-setuptools

* Tue Jan 17 2017 Igor Vlasenko <viy@altlinux.ru> 4.2.0-alt1
- automated PyPI update

* Tue Oct 21 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 3.4.0-alt1
- Initial build for Sisyphus

