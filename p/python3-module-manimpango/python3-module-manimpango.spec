%define modname ManimPango
%define pypi_name manimpango
%def_enable check

Name: python3-module-%pypi_name
Version: 0.7.1
Release: alt1

Summary: Python bindings to Pango library
Group: Development/Python3
License: GPL-3.0
Url: https://pypi.python.org/pypi/%modname

Vcs: https://github.com/ManimCommunity/ManimPango.git

Source: https://pypi.io/packages/source/m/%pypi_name/%pypi_name-%version.tar.gz

%define pango_ver 1.54
BuildRequires(pre): rpm-build-python3
BuildRequires: pkgconfig(pango) >= %pango_ver
BuildRequires: python3(cython) python3(wheel) python3(setuptools)
%{?_enable_check:BuildRequires: python3(pytest) python3(pytest-cov) python3(coverage)
# https://github.com/ManimCommunity/ManimPango/issues/110
BuildRequires: fonts-otf-abattis-cantarell}

%description
Python3 bindings for Pango for using with Manim.

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build --backend-config-settings='{"--build-option": ["build_ext", "-i"]}'

%install
%pyproject_install

%check
mv %pypi_name %pypi_name.src
%pyproject_run_pytest
mv %pypi_name.src %pypi_name

%files
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/
%doc README*


%changelog
* Mon Oct 26 2026 Yuri N. Sedunov <aris@altlinux.org> 0.7.1-alt1
- 0.7.1

* Thu Oct 23 2025 Yuri N. Sedunov <aris@altlinux.org> 0.6.1-alt1
- 0.6.1

* Tue May 06 2025 Yuri N. Sedunov <aris@altlinux.org> 0.6.0-alt1.1
- fixed build with setuptools 75.8.1

* Sun Sep 15 2024 Yuri N. Sedunov <aris@altlinux.org> 0.6.0-alt1
- 0.6.0

* Sat Oct 14 2023 Yuri N. Sedunov <aris@altlinux.org> 0.5.0-alt1
- 0.5.0

* Wed Oct 11 2023 Yuri N. Sedunov <aris@altlinux.org> 0.4.4-alt1
- first build for Sisyphus


