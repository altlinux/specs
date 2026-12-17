%define _unpackaged_files_terminate_build 1

Name: eara
Version: 0.7.0
Release: alt1

Summary: Open-source GTK4 companion for Nothing and CMF earbuds on Linux
Group: System/Configuration/Hardware
License: GPL-3.0-or-later
Url: https://oneydef.github.io/EarA-linux
VCS: https://github.com/oneydef/EarA-linux

Requires: fonts-ttf-DotGothic16

BuildArch: noarch

# Source-url: https://github.com/oneydef/EarA-linux/archive/refs/tags/v%name.tar.gz
Source: %name-%version.tar
Source1: %pyproject_deps_config_name

%pyproject_configure_without_autodiscovery
%pyproject_runtimedeps_metadata
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build

%description
EarA brings battery status, noise control, EQ, gestures, Find My
Earbuds, and Bluetooth audio controls to the Linux desktop through a native
GTK4 interface and a scriptable command-line client.

%prep
%setup
sed -i '/^\[tool\.setuptools\.data-files\]/,/^$/d' pyproject.toml
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install
pushd packaging
install -Dpm 755 %name %buildroot%_bindir/%name
install -Dpm 644 %name.desktop %buildroot%_desktopdir/%name.desktop
install -Dpm 644 %name.metainfo.xml %buildroot%_datadir/metainfo/%name.metainfo.xml
mkdir -p %buildroot%_datadir/%name/packaging
cp -r ui screenshots %buildroot%_datadir/%name/packaging/
install -Dpm 644 %name.svg %buildroot%_iconsdir/hicolor/scalable/apps/%name.svg
install -Dpm 644 %name.png %buildroot%_iconsdir/hicolor/256x256/apps/%name.png
popd

%files
%doc README.md LINEUP.md
%_bindir/%name
%_desktopdir/%name.desktop
%_datadir/%name
%_datadir/metainfo/%name.metainfo.xml
%_iconsdir/hicolor/scalable/apps/%name.svg
%_iconsdir/hicolor/256x256/apps/%name.png
%python3_sitelibdir_noarch/%name
%python3_sitelibdir_noarch/%{pyproject_distinfo %name}

%changelog
* Thu Dec 17 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 0.7.0-alt1
- initial build for ALT Linux
