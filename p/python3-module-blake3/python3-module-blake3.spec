%define _unpackaged_files_terminate_build 1
%define pypi_name blake3
Name: python3-module-blake3
Version: 1.0.12
Release: alt1
Summary: Python bindings for the BLAKE3 cryptographic hash function
License: CC0-1.0 OR Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/blake3/
Vcs: https://github.com/oconnor663/blake3-py

ExclusiveArch: x86_64 aarch64
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-maturin
BuildRequires: rust-cargo
BuildRequires: python3-devel

%filter_from_requires /^python3(/d

%description
Python bindings for the BLAKE3 cryptographic hash function.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%python3_sitelibdir/blake3/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 1.0.12-alt1
- Initial build for Sisyphus.
