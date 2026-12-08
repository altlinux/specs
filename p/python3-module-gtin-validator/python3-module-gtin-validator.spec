%def_enable snapshot

%define modname gtin-validator
%define pypi_name gtin_validator

%def_enable check

Name: python3-module-%modname
Version: 1.0.3
Release: alt1

Summary: A Python library for validating GTINs
Group: Development/Python3
License: MIT
Url: https://pypi.org/project/gtin-validator

Vcs: https://github.com/charithe/gtin-validator.git

%if_disabled snapshot
Source: https://pypi.io/packages/source/g/%pypi_name/%modname-%version.tar.gz
%else
Source: %modname-%version.tar
%endif

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(setuptools)
%{?_enable_check:BuildRequires: python3(pytest) python3(six)}

%description
Python library for validating Global Trade Item Numbers.

%prep
%setup -n %modname-%version

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%_bindir/validate-gtin
%python3_sitelibdir_noarch/gtin/*.py
%python3_sitelibdir_noarch/gtin/__pycache__/*
%python3_sitelibdir_noarch/%{pyproject_distinfo %pypi_name}
%doc README* DESCRIPTION*

%changelog
* Wed Dec 02 2026 Yuri N. Sedunov <aris@altlinux.org> 1.0.3-alt1
- first build for Sisyphus (1.0.2-5-g7fbc64e)



