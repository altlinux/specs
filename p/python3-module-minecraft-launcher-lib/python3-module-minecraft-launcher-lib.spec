%define pypi_name minecraft-launcher-lib

Name: python3-module-minecraft-launcher-lib
Version: 8.0
Release: alt1

Summary: A library for creating a custom Minecraft launcher

License: BSD-2-Clause
Group: Development/Python3
Url: https://codeberg.org/JakobDev/minecraft-launcher-lib
# Source-url: %url/archive/%version.tar.gz
Source: %name-%version.tar
Patch0: minecraft-launcher-lib-8.0-test-runtime-arches.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-pytest python3-module-requests
BuildRequires: python3-module-requests-mock

%description
A Python library for creating a custom Minecraft launcher. It provides
functions to install and launch Minecraft, authenticate Microsoft accounts,
manage launcher profiles and work with mod loaders and modpacks.

%prep
%setup
%patch0 -p1

%build
%pyproject_build

%install
%pyproject_install

%check
# Command construction uses local fixtures and needs neither Java nor network.
python3 -m pytest -o addopts= tests/test_command.py

%files
%doc README.md LICENSE
%python3_sitelibdir/minecraft_launcher_lib/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 8.0-alt1
- initial build for Sisyphus (closes: #57820)

