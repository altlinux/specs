%define _unpackaged_files_terminate_build 1
%define pypi_name huggingface_hub
%define pypi_name_kebab huggingface-hub

Name: python3-module-%pypi_name_kebab
Version: 2.6.0
Release: alt1

Summary: The official Python client for the Huggingface Hub
License: Apache-2.0
Group: Development/Python3

Url: https://github.com/huggingface/huggingface_hub
Vcs: https://github.com/huggingface/huggingface_hub
Source: %name-%version.tar

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(setuptools)

BuildArch: noarch

%description
Client library to download and publish models, datasets and other repos on the
huggingface.co hub

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%_bindir/hf
%_bindir/tiny-agents
%python3_sitelibdir_noarch/%pypi_name
%python3_sitelibdir_noarch/%pypi_name-%version.dist-info
%doc README.md

%changelog
* Sat Dec 05 2026 Anton Farygin <rider@altlinux.org> 2.6.0-alt1
- 1.31.0 -> 2.6.0
- Removed the obsolete huggingface-cli entry; use hf instead

* Sun Sep 13 2026 Maxim Tulskiy <tulskijms@altlinux.org> 1.31.0-alt1
- NMU: updated to v1.31.0.

* Mon Apr 14 2025 David Sultaniiazov <x1z53@altlinux.org> 0.30.2-alt1
- Initial build
