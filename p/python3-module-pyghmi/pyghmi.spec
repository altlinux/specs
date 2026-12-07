%define _unpackaged_files_terminate_build 1
%define oname pyghmi

%def_with check
%def_with docs

Name:           python3-module-pyghmi
Version:        1.6.20
Release:        alt1

Summary:        Python General Hardware Management Initiative (IPMI and others)

Group:          Development/Python3
License:        Apache-2.0
URL:            https://pypi.org/project/pyghmi

Source0:        %name-%version.tar

BuildArch:      noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-pbr
%if_with docs
BuildRequires:  python3-module-sphinx
BuildRequires:  python3-module-openstackdocstheme
BuildRequires:  python3-module-dateutil
%endif

%if_with check
BuildRequires: python3-module-stestr
BuildRequires: python3-module-oslotest
%endif

%add_python3_req_skip pyghmi.redfish.oem.ami.main

%description
This is a pure python implementation of the IPMI protocol.

%if_with docs
%package doc
Summary: Documentation for pyghmi
Group: Development/Documentation

%description doc
Documentation for pyghmi.
%endif

%package tests
Summary: Tests for %oname
Group: Development/Python3
Requires: %name = %EVR

%description tests
This package contains tests for %oname.

%prep
%setup

# Remove bundled egg-info
rm -rf pyghmi.egg-info

# Remove the requirements file so that pbr hooks don't add it
# to distutils requires_dist config
rm -rf {test-,}requirements.txt

%build
%pyproject_build

%if_with docs
export PYTHONPATH="$PWD"
sphinx-build-3 doc/source html
# remove the sphinx-build leftovers
rm -rf html/.{doctrees,buildinfo}
%endif

%install
%pyproject_install

%check
%__python3 -m stestr run --slowest

%files
%doc README LICENSE
%python3_sitelibdir/%oname
%python3_sitelibdir/%{pyproject_distinfo %oname}
%_bindir/fakebmc
%_bindir/pyghmicons
%_bindir/pyghmiutil
%_bindir/virshbmc
%exclude %python3_sitelibdir/%oname/tests

%if_with docs
%files doc
%doc html
%endif

%files tests
%python3_sitelibdir/%oname/tests

%changelog
* Mon Dec 07 2026 Anton Vyatkin <toni@altlinux.org> 1.6.20-alt1
- new version 1.6.20

* Mon Jul 20 2026 Anton Vyatkin <toni@altlinux.org> 1.6.19-alt1
- new version 1.6.19

* Mon Jun 15 2026 Anton Vyatkin <toni@altlinux.org> 1.6.18-alt1
- new version 1.6.18

* Thu Jun 11 2026 Anton Vyatkin <toni@altlinux.org> 1.6.17-alt1
- new version 1.6.17

* Sat Apr 25 2026 Anton Vyatkin <toni@altlinux.org> 1.6.16-alt1
- new version 1.6.16

* Fri Apr 10 2026 Anton Vyatkin <toni@altlinux.org> 1.6.15-alt1
- new version 1.6.15

* Tue Mar 17 2026 Anton Vyatkin <toni@altlinux.org> 1.6.14-alt1
- new version 1.6.14

* Thu Feb 12 2026 Anton Vyatkin <toni@altlinux.org> 1.6.13-alt1
- new version 1.6.13

* Fri Feb 06 2026 Anton Vyatkin <toni@altlinux.org> 1.6.12-alt1
- new version 1.6.12

* Fri Dec 12 2025 Anton Vyatkin <toni@altlinux.org> 1.6.11-alt1
- new version 1.6.11

* Wed Dec 10 2025 Anton Vyatkin <toni@altlinux.org> 1.6.10-alt1
- new version 1.6.10

* Tue Dec 09 2025 Anton Vyatkin <toni@altlinux.org> 1.6.9-alt1
- new version 1.6.9

* Thu Dec 04 2025 Anton Vyatkin <toni@altlinux.org> 1.6.8-alt1
- new version 1.6.8

* Fri Nov 14 2025 Anton Vyatkin <toni@altlinux.org> 1.6.7-alt1
- new version 1.6.7

* Sat Oct 18 2025 Anton Vyatkin <toni@altlinux.org> 1.6.6-alt1
- new version 1.6.6

* Tue Aug 19 2025 Anton Vyatkin <toni@altlinux.org> 1.6.5-alt1
- new version 1.6.5

* Wed Aug 06 2025 Anton Vyatkin <toni@altlinux.org> 1.6.3-alt1
- new version 1.6.3

* Mon Jun 30 2025 Anton Vyatkin <toni@altlinux.org> 1.6.2-alt1
- new version 1.6.2

* Thu May 15 2025 Anton Vyatkin <toni@altlinux.org> 1.6.1-alt1
- new version 1.6.1

* Thu Apr 24 2025 Anton Vyatkin <toni@altlinux.org> 1.6.0-alt1
- new version 1.6.0

* Mon Feb 24 2025 Anton Vyatkin <toni@altlinux.org> 1.5.77-alt1
- new version 1.5.77

* Fri Feb 14 2025 Anton Vyatkin <toni@altlinux.org> 1.5.76-alt1
- new version 1.5.76

* Thu Feb 06 2025 Anton Vyatkin <toni@altlinux.org> 1.5.75-alt1
- new version 1.5.75

* Mon Sep 09 2024 Anton Vyatkin <toni@altlinux.org> 1.5.72-alt1
- new version 1.5.72

* Wed Aug 28 2024 Anton Vyatkin <toni@altlinux.org> 1.5.71-alt1
- new version 1.5.71

* Sun Jun 16 2024 Anton Vyatkin <toni@altlinux.org> 1.5.70-alt1
- new version 1.5.70

* Sat Apr 13 2024 Anton Vyatkin <toni@altlinux.org> 1.5.69-alt1
- new version 1.5.69

* Thu Mar 28 2024 Anton Vyatkin <toni@altlinux.org> 1.5.68-alt1
- new version 1.5.68

* Mon Feb 12 2024 Anton Vyatkin <toni@altlinux.org> 1.5.67-alt1
- new version 1.5.67

* Wed Jan 24 2024 Anton Vyatkin <toni@altlinux.org> 1.5.66-alt1
- new version 1.5.66

* Tue Nov 28 2023 Anton Vyatkin <toni@altlinux.org> 1.5.65-alt1
- new version 1.5.65

* Sat Oct 21 2023 Anton Vyatkin <toni@altlinux.org> 1.5.64-alt1
- new version 1.5.64

* Mon Sep 25 2023 Anton Vyatkin <toni@altlinux.org> 1.5.63-alt1
- new version 1.5.63

* Tue Nov 10 2020 Grigory Ustinov <grenka@altlinux.org> 1.5.19-alt1
- Build new version.

* Tue Sep 15 2020 Grigory Ustinov <grenka@altlinux.org> 1.5.18-alt1
- Build new version.

* Fri Jul 31 2020 Grigory Ustinov <grenka@altlinux.org> 1.5.16-alt1
- Build new version.

* Fri Jul 03 2020 Grigory Ustinov <grenka@altlinux.org> 1.5.15-alt1
- Build new version.

* Thu Jan 09 2020 Grigory Ustinov <grenka@altlinux.org> 1.5.3-alt1
- Build new version.
- Fix license.
- Fix url.

* Wed Nov 13 2019 Grigory Ustinov <grenka@altlinux.org> 1.4.1-alt2
- Build with docs.

* Tue Oct 29 2019 Grigory Ustinov <grenka@altlinux.org> 1.4.1-alt1
- Build new version.
- Build with python3 instead of python2.

* Thu Jun 22 2017 Lenar Shakirov <snejok@altlinux.ru> 1.0.18-alt1
- 1.0.18

* Wed Sep 23 2015 Lenar Shakirov <snejok@altlinux.ru> 0.5.9-alt1
- First build for ALT (based on Fedora 0.5.9-3.fc23.src
