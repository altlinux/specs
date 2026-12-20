%define modname numpy-typing-compat
%define pypi_name numpy_typing_compat
# no tests found
%def_disable check

Name: python3-module-%modname
Version: 20261209.2.4
Release: alt1

Summary: Static typing compatibility layer for older versions of NumPy
License: BSD-3-Clause
Group: Development/Python3
Url: https://github.com/jorenham/numpy-typing-compat
Vcs: https://github.com/jorenham/numpy-typing-compat.git

Source: https://pypi.io/packages/source/n/%modname/%pypi_name-%version.tar.gz

BuildArch: noarch

Requires: python3-module-numpy >= 2.4.0

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(uv_build)
%if_enabled check
BuildRequires: python3(pytest)
BuildRequires: python3-module-numpy >= 2.4.0
%endif

%description
This package provides version-specific boolean constants and type aliases
that allow library authors to write NumPy-version-dependent static type
annotations. Intended as a helper package for optype.

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc README.md LICENSE
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 20 2026 Yuri N. Sedunov <aris@altlinux.org> 20261209.2.4-alt1
- first build for Sisyphus


