%define _unpackaged_files_terminate_build 1

Name: corestats
Version: 5.0.1
Release: alt2

Summary: System resource viewer for C Suite
License: GPL-3.0-or-later
Group: Monitoring
Url: https://gitlab.com/cubocore/coreapps/corestats

Source: %name-%version.tar

BuildRequires(pre): rpm-build-cmake

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: pkgconfig(Qt6Core)
BuildRequires: pkgconfig(cprime-core)
BuildRequires: pkgconfig(csys)
BuildRequires: libsensors3-devel

Requires: hicolor-icon-theme
Requires: libqt6-svg

%description
%summary.

%prep
%setup
sed -i "s|Utility;|System;Monitor;|" cc.cubocore.CoreStats.desktop

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%doc corestats.png LICENSE README.md
%_bindir/corestats
%_desktopdir/cc.cubocore.CoreStats.desktop
%_iconsdir/hicolor/scalable/apps/cc.cubocore.CoreStats.svg
%_datadir/metainfo/cc.cubocore.CoreStats.metainfo.xml

%changelog
* Wed Dec 30 2026 Nikolay Strelkov <snk@altlinux.org> 5.0.1-alt2
- Added libqt6-svg to Requires for icons.

* Wed Jan 07 2026 Nikolay Strelkov <snk@altlinux.org> 5.0.1-alt1
- New version 5.0.1.

* Tue Dec 30 2025 Nikolay Strelkov <snk@altlinux.org> 5.0.0-alt1
- Initial build for Sisyphus
