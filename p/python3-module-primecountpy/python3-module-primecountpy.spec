%define pypi_name primecountpy

Name: python3-module-primecountpy
Version: 0.2.1
Release: alt1

Summary: Python interface to the primecount library

License: GPL-2.0-or-later
Group: Development/Python3
URL: https://github.com/dimpase/primecountpy
# Source-url: https://files.pythonhosted.org/packages/82/0a/55d92a3733e41920c5e3fab2d0f2e4d265cfa17a87019a6fc756a9587037/primecountpy-0.2.1.tar.gz
Source: %name-%version.tar
Patch0: primecountpy-cython-import.patch

BuildRequires: rpm-build-python3
BuildRequires: gcc-c++ python3-devel python3-module-mesonpy python3-module-Cython python3-module-cysignals >= 1.13.1 meson libprimecount-devel libprimesieve-devel

%description
A Cython interface to primecount for fast prime counting, nth prime
computation and related number-theoretic calculations.

%prep
%setup
%patch0 -p1

%build
%pyproject_build --backend-config-settings='{"setup-args": ["--wrap-mode=nofallback"]}'

%install
%pyproject_install

%files
%python3_sitelibdir/primecountpy/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.1-alt1
- initial build for ALT Sisyphus

