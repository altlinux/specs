%define _unpackaged_files_terminate_build 1
%define pypi_name outlines-core
Name: python3-module-outlines-core
Version: 0.2.14
Release: alt1
Summary: Structured Text Generation in Rust
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/outlines-core/
Vcs: https://github.com/dottxt-ai/outlines-core

ExclusiveArch: x86_64 aarch64
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-maturin
BuildRequires: rust-cargo
BuildRequires: python3-devel

%filter_from_requires /^python3(/d

%description
Structured Text Generation in Rust.

%prep
%setup

%build
export CFLAGS="%{optflags} -fno-lto"
export CXXFLAGS="%{optflags} -fno-lto"
export FFLAGS="%{optflags} -fno-lto"
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%python3_sitelibdir/outlines_core/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.2.14-alt1
- Initial build for Sisyphus.
