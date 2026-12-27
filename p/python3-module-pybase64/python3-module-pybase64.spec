%define _unpackaged_files_terminate_build 1
%define pypi_name pybase64

Name: python3-module-pybase64
Version: 1.5.2
Release: alt1
Summary: Fast Base64 encoding/decoding
License: BSD-2-Clause
Group: Development/Python3
Url: https://pypi.org/project/pybase64/
Vcs: https://github.com/mayeut/pybase64

ExclusiveArch: x86_64 aarch64
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: python3-devel

%filter_from_requires /^python3(/d

%description
Fast Base64 encoding/decoding.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.rst LICENSE
%python3_sitelibdir/pybase64/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}
%_bindir/pybase64

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 1.5.2-alt1
- Initial build for Sisyphus.
