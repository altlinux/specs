%define _unpackaged_files_terminate_build 1

Name: python3-module-fastsafetensors
Version: 0.5.0
Release: alt1
Summary: High-performance safetensors model loader
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/fastsafetensors/
Vcs: https://github.com/foundation-model-stack/fastsafetensors

ExclusiveArch: x86_64 aarch64
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-pybind11
BuildRequires: python3-devel
BuildRequires: gcc-c++

%filter_from_requires /^python3(/d

Requires: pytorch
Requires: python3-module-typer

%description
fastsafetensors is a high-performance safetensors model loader with
GPU-accelerated loading via direct storage and GPU direct storage APIs.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%python3_sitelibdir/fastsafetensors/
%python3_sitelibdir/%{pyproject_distinfo fastsafetensors}

%changelog
* Mon Dec 28 2026 Pavel Shilov <zerospirit@altlinux.org> 0.5.0-alt1
- updated from 0.3.2 to 0.5.0

* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.3.2-alt1
- Initial build for Sisyphus.
