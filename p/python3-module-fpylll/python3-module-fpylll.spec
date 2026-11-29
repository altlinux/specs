%define pypi_name fpylll

Name: python3-module-fpylll
Version: 0.6.4
Release: alt1

Summary: Python interface to the fplll lattice reduction library

License: GPL-2.0-or-later
Group: Development/Python3
URL: https://github.com/fplll/fpylll
# Source-url: https://files.pythonhosted.org/packages/6b/46/a2ee5fb35426405f76739958b16427c0cc2e06a694b8532ab7ec43ae1683/fpylll-0.6.4.tar.gz
Source: %name-%version.tar
Patch: fpylll-cython-imports.patch

BuildRequires: rpm-build-python3
BuildRequires: gcc-c++ python3-devel python3-module-setuptools python3-module-wheel python3-module-Cython python3-module-cysignals >= 1.13.1 python3-module-numpy libnumpy-py3-devel libfplll-devel >= 5.5.0 libgmp-devel libmpfr-devel

%description
A Python interface to fplll for lattice basis reduction over the integers,
including LLL, BKZ, shortest vector and closest vector algorithms.

%prep
%setup
%patch -p1

%build
%pyproject_build

%install
%pyproject_install

%files
%python3_sitelibdir/fpylll/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 0.6.4-alt1
- initial build for ALT Sisyphus

