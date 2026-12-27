%define _unpackaged_files_terminate_build 1
%define pypi_name einops
Name: python3-module-einops
Version: 0.8.2
Release: alt1
Summary: A new flavour of deep learning operations
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/einops/
Vcs: https://github.com/arogozhnikov/einops

BuildArch: noarch
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-hatchling
BuildRequires: python3-module-wheel

%filter_from_requires /^python3(/d

%description
A new flavour of deep learning operations.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%python3_sitelibdir/einops/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.8.2-alt1
- Initial build for Sisyphus.
