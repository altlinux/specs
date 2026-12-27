%define _unpackaged_files_terminate_build 1
%define pypi_name apache-tvm-ffi
Name: python3-module-apache-tvm-ffi
Version: 0.1.16
Release: alt1
Summary: Apache TVM FFI: C++/Python FFI library for TVM
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/apache-tvm-ffi/
Vcs: https://github.com/apache/tvm-ffi

ExclusiveArch: x86_64 aarch64
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-scikit-build-core
BuildRequires: python3-module-Cython
BuildRequires: python3-module-setuptools_scm
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: python3-devel

%filter_from_requires /^python3(/d

Requires: python3-module-typing_extensions

%description
Apache TVM FFI: C++/Python FFI library for TVM.

%prep
%setup

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%version
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%python3_sitelibdir/tvm_ffi/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}
%_bindir/tvm-ffi-config
%_bindir/tvm-ffi-stubgen

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.1.16-alt1
- Initial build for Sisyphus.
