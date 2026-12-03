%define oname mechanize

Name: python3-module-%oname
Version: 0.4.11
Release: alt1

Summary: Stateful programmatic web browsing

License: BSD ZPL
Group: Development/Python3
Url: https://github.com/python-mechanize/mechanize

Packager: Vitaly Lipatov <lav@altlinux.ru>

# Source-url: https://files.pythonhosted.org/packages/source/m/%oname/%oname-%version.tar.gz
Source: %name-%version.tar
Source1: pyproject_deps.json

BuildArch: noarch

BuildRequires: rpm-build-intro >= 2.2.4
BuildRequires: rpm-build-python3
BuildRequires(pre): rpm-macros-pyproject >= 0.3.1
BuildRequires: rpm-build-pyproject >= 0.3.1
BuildRequires: python3-module-setuptools python3-module-wheel

%pyproject_runtimedeps_metadata

%description
Stateful programmatic web browsing in Python,
after Andy Lester's Perl module WWW::Mechanize.

%prep
%setup

%build
%pyproject_deps_resync_metadata
%pyproject_build

%install
%pyproject_install

%files
%doc examples/
%python3_sitelibdir/mechanize/
%python3_sitelibdir/%{pyproject_distinfo %oname}/

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 0.4.11-alt1
- new version 0.4.11
- add BuildRequires: rpm-macros-pyproject, rpm-build-pyproject
- generate runtime dependencies from upstream metadata
- add BuildRequires: python3-module-setuptools, python3-module-wheel
- switch to pyproject macros to generate the html5lib runtime requirement
- fix credential disclosure on cross-origin redirects
- use the canonical PyPI source download host

* Tue Mar 18 2025 Vitaly Lipatov <lav@altlinux.ru> 0.4.10-alt1
- new version 0.4.10 (with rpmrb script)

* Sun Feb 18 2024 Vitaly Lipatov <lav@altlinux.ru> 0.4.9-alt1
- new version 0.4.9 (with rpmrb script)

* Mon Jul 18 2022 Vitaly Lipatov <lav@altlinux.ru> 0.4.8-alt1
- new version 0.4.8 (with rpmrb script)

* Mon Apr 04 2022 Vitaly Lipatov <lav@altlinux.ru> 0.4.7-alt1
- new version 0.4.7 (with rpmrb script)

* Sun Nov 08 2020 Vitaly Lipatov <lav@altlinux.ru> 0.4.5-alt1
- new version 0.4.5 (with rpmrb script)

* Sun Nov 08 2020 Vitaly Lipatov <lav@altlinux.ru> 0.4.3-alt2
- build python3 package separately

* Mon Oct 07 2019 Vitaly Lipatov <lav@altlinux.ru> 0.4.3-alt1
- new version 0.4.3 (with rpmrb script)

* Sun Jun 30 2019 Vitaly Lipatov <lav@altlinux.ru> 0.4.2-alt1
- new version (0.4.2) with rpmgs script

* Wed May 16 2018 Andrey Bychkov <mrdrew@altlinux.org> 0.2.5-alt1.1.1.2
- (NMU) rebuild with python3.6

* Sun Mar 13 2016 Ivan Zakharyaschev <imz@altlinux.org> 0.2.5-alt1.1.1.1
- (NMU) rebuild with rpm-build-python3-0.1.9
  (for common python3/site-packages/ and auto python3.3-ABI dep when needed)

* Thu Jan 28 2016 Mikhail Efremov <sem@altlinux.org> 0.2.5-alt1.1.1
- NMU: Use buildreq for BR.

* Thu Jul 17 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.2.5-alt1.1
- Added module for Python 3

* Sun Aug 04 2013 Vitaly Lipatov <lav@altlinux.ru> 0.2.5-alt1
- new version 0.2.5 (with rpmrb script)

* Mon Oct 24 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 0.1.11-alt1.1
- Rebuild with Python-2.7

* Mon Feb 08 2010 Vitaly Lipatov <lav@altlinux.ru> 0.1.11-alt1
- new version 0.1.11 (with rpmrb script)

* Sat Nov 21 2009 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.1.10-alt3
- Rebuilt with python 2.6

* Thu Feb 19 2009 Vitaly Lipatov <lav@altlinux.ru> 0.1.10-alt2
- build as noarch

* Mon Dec 15 2008 Vitaly Lipatov <lav@altlinux.ru> 0.1.10-alt1
- new version 0.1.10 (with rpmrb script)

* Wed Jul 16 2008 Vitaly Lipatov <lav@altlinux.ru> 0.1.7b-alt1
- initial build for ALT Linux Sisyphus

