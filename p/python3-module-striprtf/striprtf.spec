%define _unpackaged_files_terminate_build 1
%define pypi_name striprtf

Name: python3-module-%pypi_name
Version: 0.0.35
Release: alt1

Summary: A simple library to convert rtf to text
License: BSD-3-Clause
Group: Development/Python3

Url: https://pypi.org/project/striprtf
Vcs: https://github.com/joshy/striprtf

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling python3-module-wheel

BuildArch: noarch

Source: %name-%version.tar

%description
%summary.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc *.md
%_bindir/%pypi_name
%python3_sitelibdir/%pypi_name
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Fri Dec 04 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.0.35-alt1
- Initial build for ALT Linux.

