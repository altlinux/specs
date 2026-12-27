%define _unpackaged_files_terminate_build 1
%define pypi_name compressed-tensors
Name: python3-module-compressed-tensors
Version: 0.17.0
Release: alt1
Summary: Library for utilization of compressed safetensors of neural network models
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/compressed-tensors/
Vcs: https://github.com/vllm-project/compressed-tensors

ExclusiveArch: x86_64 aarch64
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-setuptools_scm

%filter_from_requires /^python3(/d

Requires: pytorch
Requires: python3-module-transformers
Requires: python3-module-pydantic
Requires: python3-module-loguru

%description
Library for utilization of compressed safetensors of neural network models.

%prep
%setup

%build
export BUILD_TYPE=release
export SETUPTOOLS_SCM_PRETEND_VERSION=%version
%pyproject_build

%install
%pyproject_install
mkdir -p %buildroot%python3_sitelibdir
mv %buildroot%python3_sitelibdir_noarch/compressed_tensors %buildroot%python3_sitelibdir/
mv %buildroot%python3_sitelibdir_noarch/compressed_tensors-*.dist-info %buildroot%python3_sitelibdir/

%files
%doc README.md LICENSE
%python3_sitelibdir/compressed_tensors/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.17.0-alt1
- Initial build for Sisyphus.
