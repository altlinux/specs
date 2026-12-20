%define modname array-api-compat
%define pypi_name array_api_compat
%define ver_major 1.16
%def_enable check

Name: python3-module-%modname
Version: %ver_major.0
Release: alt1

Summary: Compatibility layer for common array libraries to support the Array API
License: MIT
Group: Development/Python3
Url: https://github.com/data-apis/array-api-compat
Vcs: https://github.com/data-apis/array-api-compat.git

Source: https://github.com/data-apis/array-api-compat/releases/download/%ver_major/%pypi_name-%version.tar.gz

BuildArch: noarch

%filter_from_requires /cupy/d
%filter_from_requires /torch/d
%filter_from_requires /vendor/d

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(mesonpy) meson

%if_enabled check
BuildRequires: python3(pytest)
BuildRequires: python3-module-numpy >= 2.0.0
%endif

%description
This is a small wrapper around common array libraries that is compatible
with the Array API standard. Currently, NumPy, CuPy, PyTorch, Dask, JAX,
mparray, ndonnx, sparse and dpnp are supported.

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -k "numpy or common"

%files
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}
%doc README.md LICENSE

%changelog
* Sun Dec 20 2026 Yuri N. Sedunov <aris@altlinux.org> 1.16.0-alt1
- first build for Sisyphus


