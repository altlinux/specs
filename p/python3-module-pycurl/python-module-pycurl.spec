%define oname pycurl

Name: python3-module-pycurl
Version: 7.49.1
Release: alt1

Summary: Python bindings to libcurl
License: LGPLv2.1 and MIT
Group: Development/Python3
Url: https://github.com/pycurl/pycurl
VCS: https://github.com/pycurl/pycurl.git
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-python3
BuildRequires(pre): libcurl
BuildRequires: python3-module-setuptools rpm-build-python3
BuildRequires: libcurl-devel libgnutls-devel
Requires: libcurl >= %get_version libcurl

%description
This module provides the Python bindings to libcurl.

%prep
%setup

%build
%add_optflags -fno-strict-aliasing
%pyproject_build

%install
%pyproject_install

%files
%python3_sitelibdir/*

%changelog
* Sat Dec 19 2026 Anton Farygin <rider@altlinux.org> 7.49.1-alt1
- 7.48.0 -> 7.49.1

* Sat Dec 05 2026 Anton Farygin <rider@altlinux.org> 7.48.0-alt1
- 7.47.0 -> 7.48.0

* Wed Jul 22 2026 Anton Farygin <rider@altlinux.org> 7.47.0-alt1
- 7.46.0 -> 7.47.0

* Mon Jun 22 2026 Anton Farygin <rider@altlinux.org> 7.46.0-alt1
- 7.45.7 -> 7.46.0

* Fri Jan 23 2026 Anton Farygin <rider@altlinux.org> 7.45.7-alt1
- 7.45.6 -> 7.45.7

* Tue Apr 15 2025 Anton Farygin <rider@altlinux.com> 7.45.6-alt1
- 7.45.4 -> 7.45.6

* Sat Jan 18 2025 Anton Farygin <rider@altlinux.ru> 7.45.4-alt1
- 7.45.3 -> 7.45.4

* Mon May 06 2024 Anton Farygin <rider@altlinux.ru> 7.45.3-alt1
- update to 7.45.3

* Sat Apr 01 2023 Anton Farygin <rider@altlinux.ru> 7.45.2-alt1
- update to 7.45.2

* Mon Oct 12 2020 Vitaly Lipatov <lav@altlinux.ru> 7.43.0.6-alt3
- use get_version macro for get package version

* Tue Oct 06 2020 Vitaly Lipatov <lav@altlinux.ru> 7.43.0.6-alt2
- the package needs python 3.5 or above

* Sun Sep 20 2020 Vitaly Lipatov <lav@altlinux.ru> 7.43.0.6-alt1
- new version 7.43.0.6 (with rpmrb script)
- require libcurl not older than was at building time (ALT bug 25431)

* Wed Mar 18 2020 Pavel Skrylev <majioa@altlinux.org> 7.43.0.2-alt3
- fixed (!) inconsistency error to in libcurl versions 7.65.0 and 7.68.0 (fixes #38235)

* Thu Feb 20 2020 Andrey Bychkov <mrdrew@altlinux.org> 7.43.0.2-alt2
- Build for python2 disabled.

* Sun Nov 04 2018 Vitaly Lipatov <lav@altlinux.ru> 7.43.0.2-alt1
- new version 7.43.0.2 (with rpmrb script)

* Thu Sep 06 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 7.43.0.1-alt2
- NMU: rebuilt with openssl 1.1.

* Sat Jun 09 2018 Vitaly Lipatov <lav@altlinux.ru> 7.43.0.1-alt1
- new version 7.43.0.1 (with rpmrb script)

* Thu Mar 22 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 7.43.0-alt1.1
- (NMU) Rebuilt with python-3.6.4.

* Sat Apr 23 2016 Vitaly Lipatov <lav@altlinux.ru> 7.43.0-alt1
- new version (7.43.0) with rpmgs script

* Thu Mar 17 2016 Ivan Zakharyaschev <imz@altlinux.org> 7.19.5.3-alt1.1.1
- (NMU) rebuild with python3-3.5 & rpm-build-python3-0.1.10
  (for ABI dependence and new python3(*) reqs)

* Thu Jan 28 2016 Mikhail Efremov <sem@altlinux.org> 7.19.5.3-alt1.1
- NMU: Use buildreq for BR.

* Sun Jan 03 2016 Vitaly Lipatov <lav@altlinux.ru> 7.19.5.3-alt1
- new version 7.19.5.3 (with rpmrb script)

* Sun Aug 24 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 7.19.5-alt1
- Version 7.19.5
- Added module for Python 3

* Wed Apr 02 2014 Vitaly Lipatov <lav@altlinux.ru> 7.19.3.1-alt1
- new version 7.19.3.1 (with rpmrb script)

* Thu Jan 09 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 7.19.0.3-alt1
- Version 7.19.0.3

* Thu Apr 12 2012 Vitaly Kuznetsov <vitty@altlinux.ru> 7.19.0-alt1.2.1.1
- Rebuild to remove redundant libpython2.7 dependency

* Thu Oct 20 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 7.19.0-alt1.2.1
- Rebuild with Python-2.7

* Tue Mar 29 2011 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 7.19.0-alt1.2
- Rebuilt for debuginfo

* Sun Mar 20 2011 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 7.19.0-alt1.1
- Fixed build

* Thu Dec 02 2010 Ivan Fedorov <ns@altlinux.org> 7.19.0-alt1
- 7.19.0

* Sat Nov 21 2009 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 7.16.4-alt2
- Rebuilt with python 2.6

* Tue Jan 29 2008 Grigory Batalov <bga@altlinux.ru> 7.16.4-alt1.1
- Rebuilt with python-2.5.

* Wed Jan 02 2008 Vitaly Lipatov <lav@altlinux.ru> 7.16.4-alt1
- new version 7.16.4 (with rpmrb script)

* Sat Apr 07 2007 Vitaly Lipatov <lav@altlinux.ru> 7.16.1-alt1
- new version 7.16.1 (with rpmrb script)

* Sun Feb 04 2007 Vitaly Lipatov <lav@altlinux.ru> 7.16-alt0.1cvs
- build from CVS 20070204

* Sat Nov 11 2006 Vitaly Lipatov <lav@altlinux.ru> 7.15.5.1-alt0.1
- initial build for ALT Linux Sisyphus
