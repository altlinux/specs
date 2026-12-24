%define oname steam-api
%define pypi_name python_steam_api

Name: python3-module-%oname
Version: 2.20
Release: alt1

Summary: This library providing of steam-api

Url: https://github.com/deivit24/python-steam-api
License: MIT
Group: Development/Python3

# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar
Patch0: fix-package-version.patch

BuildRequires(pre): rpm-build-intro
BuildRequires(pre): rpm-build-python3
BuildRequires: python3(setuptools)
BuildRequires: python3(wheel)

BuildArch: noarch

%description
%summary

%prep
%setup
%autopatch -p1

%build
%pyproject_build

%install
%pyproject_install

%files
%python3_sitelibdir/steam_web_api
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Thu Dec 24 2026 Mikhail Tergoev <fidel@altlinux.org> 2.20-alt1
- updated from 2.2.0 to 2.20
- fixed FTBFS

* Mon Aug 25 2025 Mikhail Tergoev <fidel@altlinux.org> 2.2.0-alt1
- 2.2.0

* Tue Mar 04 2025 Mikhail Tergoev <fidel@altlinux.org> 2.1.1-alt1
- 2.1.1

* Sat Feb 15 2025 Mikhail Tergoev <fidel@altlinux.org> 2.1.0-alt1
- 2.1.0

* Tue Aug 27 2024 Mikhail Tergoev <fidel@altlinux.org> 2.0.4-alt1
- 2.0.4

* Tue Aug 13 2024 Mikhail Tergoev <fidel@altlinux.org> 2.0.3-alt2
- fixed build for p11

* Tue Aug 06 2024 Mikhail Tergoev <fidel@altlinux.org> 2.0.3-alt1
- initial build for ALT Sisyphus
