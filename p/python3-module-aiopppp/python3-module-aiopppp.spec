%define _unpackaged_files_terminate_build 1
%define module_name aiopppp

Name: python3-module-%module_name
Version: 0.2.3
Release: alt1
Summary: Async Python library for PPPP cameras

Group: Development/Python3
License: Apache-2.0
URL: https://pypi.org/project/aiopppp
VCS: https://github.com/devbis/aiopppp

Source: %name-%version.tar
Patch: fix-return-in-finally.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3(setuptools)
BuildRequires: python3(wheel)

%description
An asynchronous Python library for connecting to PPPP-enabled cameras.

%prep
%setup -q
%patch -p1

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md
%python3_sitelibdir/%module_name
%python3_sitelibdir/%{pyproject_distinfo %module_name}

%changelog
* Thu Jul 30 2026 Daniil Antonenko <danto@altlinux.org> 0.2.3-alt1
- Initial build for Sisyphus
