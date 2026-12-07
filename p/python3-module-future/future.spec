%define _unpackaged_files_terminate_build 1
%define oname future

Name: python3-module-%oname
Version: 1.0.0
Release: alt3
Summary: Clean single-source support for Python 3 and 2

License: MIT
Group: Development/Python3
Url: https://python-future.org/

# https://github.com/PythonCharmers/python-future.git
Source: %name-%version.tar
Patch1: %oname-%version-skip_tests_with_connection_errors.patch
BuildArch: noarch

BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3(wheel)

# filter requires of self
%filter_from_requires /python3\(\.[[:digit:]]\)\?(future\..*)/d
%filter_from_requires /python3(lib2to3/d
%filter_from_requires /python3(imghdr/d
%filter_from_requires /python3(sndhdr/d
%filter_from_requires /python3(uu/d

%description
future is the missing compatibility layer between Python 3 and Python 2.
It allows you to use a single, clean Python 3.x-compatible codebase to
support both Python 3 and Python 2 with minimal overhead.

%prep
%setup
%autopatch -p1

%build
%pyproject_build

%install
%pyproject_install

# don't package tests
rm -rv %buildroot%python3_sitelibdir/*/*/test
rm -rv %buildroot%python3_sitelibdir/*/tests

rm -rv %buildroot%_bindir/*

%files
%doc *.txt *.rst
%python3_sitelibdir/%oname
%python3_sitelibdir/libfuturize
%python3_sitelibdir/libpasteurize
%python3_sitelibdir/past
%python3_sitelibdir/%oname-%version.dist-info

%changelog
* Tue Dec 01 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.0-alt3
- restore package for Seafile 13 Seahub dependency.
- use setuptools and wheel build requirements; drop incompatible tox tests.
- drop python3(pytest), python3(tox), python3(tox_console_scripts).
- remove python3(tox_no_deps) BuildRequires because tests need network.
- move rpm-build-python3 from pre to regular BuildRequires.
- add python3-module-wheel to BuildRequires for pyproject builds.
- replace python3(setuptools) with python3-module-setuptools.

* Wed Jul 23 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.0.0-alt2
- update to git.2d56f83a
- fixed FTBFS

* Sat Oct 26 2024 Grigory Ustinov <grenka@altlinux.org> 1.0.0-alt1.1
- Fixed FTBFS.

* Tue Mar 05 2024 Grigory Ustinov <grenka@altlinux.org> 1.0.0-alt1
- Automatically updated to 1.0.0.

* Sat Feb 03 2024 Grigory Ustinov <grenka@altlinux.org> 0.18.3-alt3
- Fixed FTBFS with python 3.12.

* Wed Aug 16 2023 Alexey Sheplyakov <asheplyakov@altlinux.org> 0.18.3-alt2
- Fixed FTBFS with python 3.11.

* Thu May 18 2023 Grigory Ustinov <grenka@altlinux.org> 0.18.3-alt1
- Automatically updated to 0.18.3.

* Tue Aug 03 2021 Grigory Ustinov <grenka@altlinux.org> 0.18.2-alt2
- Drop python2 support.

* Thu Apr 15 2021 Stanislav Levin <slev@altlinux.org> 0.18.2-alt1
- 0.16.0 -> 0.18.2.
- Reenabled testing for Python3.

* Tue Jul 25 2017 Terechkov Evgenii <evg@altlinux.org> 0.16.0-alt2
- Skip findreq on some carried modules

* Wed Jun 21 2017 Terechkov Evgenii <evg@altlinux.org> 0.16.0-alt1
- 0.16.0

* Sun Mar 13 2016 Ivan Zakharyaschev <imz@altlinux.org> 0.15.0-alt1.git20150725.1.1
- (NMU) rebuild with rpm-build-python3-0.1.9
  (for common python3/site-packages/ and auto python3.3-ABI dep when needed)

* Thu Jan 28 2016 Mikhail Efremov <sem@altlinux.org> 0.15.0-alt1.git20150725.1
- NMU: Use buildreq for BR.

* Wed Aug 26 2015 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.15.0-alt1.git20150725
- Version 0.15.0

* Wed Apr 22 2015 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.14.3-alt1.git20150203
- Version 0.14.3

* Fri Jul 11 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.12.3-alt1
- Initial build for Sisyphus
