%global _unpackaged_files_terminate_build 1
%define pypi_name kernels

%def_with check

Name: python3-module-kernels
Version: 0.19.1
Release: alt1
Summary: Download compute kernels
Group: Development/Python3
License: Apache-2.0
Url: https://pypi.org/project/kernels/
VCS: https://github.com/huggingface/kernels
AutoReq: yes, nopython3

Source0: %name-%version.tar
Source1: %pyproject_deps_config_name
Source2: %name-%version-vendor.tar.zst

BuildRequires(pre): rpm-build-pyproject
BuildRequires: rust-cargo
%pyproject_builddeps_build
%pyproject_runtimedeps_metadata
Requires: python3-module-huggingface-hub >= 1.32.0

%description
Download compute kernels


%prep
%setup -a 2
cd kernels
export CARGO_NET_OFFLINE=true MATURIN_PEP517_ARGS=--locked
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
cd kernels
export CARGO_NET_OFFLINE=true MATURIN_PEP517_ARGS=--locked
%pyproject_build

%install
cd kernels
%pyproject_install

%check
# The upstream suite needs additional frameworks and remote kernels.
PYTHONPATH=%buildroot%python3_sitelibdir/kernels \
    %__python3 -c 'from _rust import KernelName'

%files
%_bindir/kernels
%python3_sitelibdir/kernels/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sat Dec 05 2026 Anton Farygin <rider@altlinux.org> 0.19.1-alt1
- Initial build for ALT Linux.

