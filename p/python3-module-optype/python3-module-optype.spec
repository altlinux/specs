%define pypi_name optype
%def_enable check

Name: python3-module-%pypi_name
Version: 0.20.0
Release: alt1

Summary: Building blocks for precise and flexible type hints
License: BSD-3-Clause
Group: Development/Python3
Url: https://github.com/jorenham/optype
Vcs: https://github.com/jorenham/optype.git

Source: https://pypi.io/packages/source/o/%pypi_name/%pypi_name-%version.tar.gz

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(uv_build)
%if_enabled check
BuildRequires: python3(pytest) python3(xdist)
BuildRequires: python3-module-numpy >= 2.0.0
BuildRequires: python3(numpy_typing_compat)
%endif

%description
optype provides single-method protocols for every dunder, exact types
that reject sneaky subtypes, and typed operators, so you can express
what your code really accepts. It works with every modern type checker
(mypy, basedpyright, pyright, refly, ty) and with runtime checkers
like beartype. Optional NumPy support included.

Required by python3-module-scipy-stubs.

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%_bindir/%pypi_name
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}
%doc README.md LICENSE

%changelog
* Sun Dec 20 2026 Yuri N. Sedunov <aris@altlinux.org> 0.20.0-alt1
- first build for Sisyphus


