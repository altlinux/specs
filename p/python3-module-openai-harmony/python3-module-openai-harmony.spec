%define _unpackaged_files_terminate_build 1
%define pypi_name openai-harmony
Name: python3-module-openai-harmony
Version: 0.0.8
Release: alt1
Summary: OpenAI's response format for its open-weight model series gpt-oss
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/openai-harmony/
Vcs: https://github.com/openai/harmony

ExclusiveArch: x86_64 aarch64
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-maturin
BuildRequires: rust-cargo
BuildRequires: python3-devel

%filter_from_requires /^python3(/d

Requires: python3-module-pydantic

%description
OpenAI's response format for its open-weight model series gpt-oss.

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
%python3_sitelibdir/openai_harmony/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.0.8-alt1
- Initial build for Sisyphus.
