%define oname rabbitpy

%def_with check

Name: python3-module-%oname
Version: 4.0.0
Release: alt1

Summary: A pure python, thread-safe, minimalistic and pythonic RabbitMQ client library
License: BSD-3-Clause
Group: Development/Python3
Url: https://pypi.python.org/pypi/rabbitpy/
Vcs: https://github.com/gmr/rabbitpy.git


Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling
%if_with check
BuildRequires: python3-module-pamqp
BuildRequires: python3-module-python-dotenv
%endif

%description
A pure python, thread-safe, minimalistic and pythonic BSD Licensed
AMQP/RabbitMQ library that supports Python 2.6+ and Python 3.2+.
rabbitpy aims to provide a simple and easy to use API for interfacing
with RabbitMQ, minimizing the programming overhead often found in other
libraries.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -v --ignore tests/test_integration.py

%files
%doc README.*
%python3_sitelibdir/%oname
%python3_sitelibdir/%oname-%version.dist-info

%changelog
* Mon Dec 07 2026 Anton Vyatkin <toni@altlinux.org> 4.0.0-alt1
- New version 4.0.0.

* Wed Sep 09 2026 Anton Vyatkin <toni@altlinux.org> 3.0.2-alt1
- New version 3.0.2.

* Fri Aug 04 2023 Michael Shigorin <mike@altlinux.org> 2.0.1-alt3
- Fix build --without check

* Thu Jul 20 2023 Anton Vyatkin <toni@altlinux.org> 2.0.1-alt2
- Fix FTBFS (migrate to new pamqp v3.x)

* Thu Mar 30 2023 Anton Vyatkin <toni@altlinux.org> 2.0.1-alt1
- New version 2.0.1.

* Fri Apr 17 2020 Andrey Bychkov <mrdrew@altlinux.org> 0.23.0-alt2.git20141105.1.2
- Build for python2 disabled.

* Wed May 16 2018 Andrey Bychkov <mrdrew@altlinux.org> 0.23.0-alt1.git20141105.1.2
- (NMU) rebuild with python3.6

* Sun Mar 13 2016 Ivan Zakharyaschev <imz@altlinux.org> 0.23.0-alt1.git20141105.1.1
- (NMU) rebuild with rpm-build-python3-0.1.9
  (for common python3/site-packages/ and auto python3.3-ABI dep when needed)

* Thu Jan 28 2016 Mikhail Efremov <sem@altlinux.org> 0.23.0-alt1.git20141105.1
- NMU: Use buildreq for BR.

* Thu Nov 06 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.23.0-alt1.git20141105
- Version 0.23.0

* Tue Nov 04 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.21.1-alt1.git20141030
- Initial build for Sisyphus

