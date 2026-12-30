%define _unpackaged_files_terminate_build 1

Name: corepad
Version: 5.0.1
Release: alt2

Summary: Document editor for C Suite
License: GPL-3.0-or-later
Group: Text tools
Url: https://gitlab.com/cubocore/coreapps/corepad

Source: %name-%version.tar

BuildRequires(pre): rpm-build-cmake

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: pkgconfig(Qt6Core)
BuildRequires: pkgconfig(cprime-core)

Requires: hicolor-icon-theme
Requires: libqt6-svg

%description
%summary.

%prep
%setup

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%doc corepad.png LICENSE README.md
%_bindir/corepad
%_desktopdir/cc.cubocore.CorePad.desktop
%_iconsdir/hicolor/scalable/apps/cc.cubocore.CorePad.svg
%_datadir/metainfo/cc.cubocore.CorePad.metainfo.xml

%changelog
* Wed Dec 30 2026 Nikolay Strelkov <snk@altlinux.org> 5.0.1-alt2
- Added libqt6-svg to Requires for icons.

* Fri Feb 13 2026 Nikolay Strelkov <snk@altlinux.org> 5.0.1-alt1
- New version 5.0.1.

* Tue Dec 30 2025 Nikolay Strelkov <snk@altlinux.org> 5.0.0-alt1
- Initial build for Sisyphus
