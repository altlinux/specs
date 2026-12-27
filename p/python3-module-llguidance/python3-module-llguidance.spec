%define _unpackaged_files_terminate_build 1
%define pypi_name llguidance
Name: python3-module-llguidance
Version: 1.7.6
Release: alt1
Summary: Bindings for the Low-level Guidance (llguidance) library
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/llguidance/
Vcs: https://github.com/microsoft/llguidance

ExclusiveArch: x86_64 aarch64
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-maturin
BuildRequires: rust-cargo
BuildRequires: python3-devel

%filter_from_requires /^python3(/d

%description
Bindings for the Low-level Guidance (llguidance) library.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%python3_sitelibdir/llguidance/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 1.7.6-alt1
- Initial build for Sisyphus.
