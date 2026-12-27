%define _unpackaged_files_terminate_build 1
%define pypi_name xgrammar
Name: python3-module-xgrammar
Version: 0.2.9
Release: alt1
Summary: Efficient, Flexible and Portable Structured Generation
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/xgrammar/
Vcs: https://github.com/mlc-ai/xgrammar

ExclusiveArch: x86_64 aarch64
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-scikit-build-core
BuildRequires: python3-module-setuptools_scm
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: python3-devel
BuildRequires: python3-module-apache-tvm-ffi

%define _findreq_skiplist /usr/lib64/python3/site-packages/xgrammar/libxgrammar_bindings.so

%filter_from_requires /^python3(/d

Requires: python3-module-apache-tvm-ffi
Requires: python3-module-pydantic
Requires: pytorch
Requires: python3-module-transformers
Requires: python3-module-numpy
Requires: python3-module-typing_extensions

%description
Efficient, Flexible and Portable Structured Generation.

%prep
%setup

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%version
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%python3_sitelibdir/xgrammar/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.2.9-alt1
- Initial build for Sisyphus.
