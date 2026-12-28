%define _unpackaged_files_terminate_build 1

Name: python3-module-nvtx
Version: 0.2.17
Release: alt1
Summary: Python NVTX - Python code annotation library
License: Apache-2.0 WITH LLVM-exception
Group: Development/Python3
Url: https://pypi.org/project/nvtx/
Vcs: https://github.com/NVIDIA/NVTX

ExclusiveArch: x86_64 aarch64
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-Cython
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-devel
BuildRequires: gcc-c++

%filter_from_requires /^python3(/d

%description
Python NVTX provides Python annotations for the NVIDIA Tools Extension
library (NVTX). It allows marking code ranges, events and domains for
profiling with NVIDIA Nsight and other NVTX-aware tools.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc LICENSE.txt README.md
%python3_sitelibdir/nvtx/
%python3_sitelibdir/%{pyproject_distinfo nvtx}

%changelog
* Mon Dec 28 2026 Pavel Shilov <zerospirit@altlinux.org> 0.2.17-alt1
- updated from 0.2.15 to 0.2.17

* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.2.15-alt1
- Initial build for Sisyphus.
