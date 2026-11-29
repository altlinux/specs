%define pypi_name conway-polynomials

Name: python3-module-conway-polynomials
Version: 0.10
Release: alt1

Summary: Python interface to Conway polynomial coefficients

License: GPL-3.0-or-later
Group: Development/Python3
URL: https://github.com/sagemath/conway-polynomials
# Source-url: https://files.pythonhosted.org/packages/a4/73/2601b755e76fa1d90f19541d80d43b97bfa1d5c9bc284e79c8f8180ba317/conway_polynomials-0.10.tar.gz
Source: %name-%version.tar

BuildArch: noarch
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel

%description
A database of precomputed Conway polynomial coefficients with a cached
Python interface indexed by characteristic and degree.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%python3_sitelibdir/conway_polynomials/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 0.10-alt1
- initial build for ALT Sisyphus

