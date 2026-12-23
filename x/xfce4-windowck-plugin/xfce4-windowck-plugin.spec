Name: xfce4-windowck-plugin
Version: 0.6.2
Release: alt1

Summary: Put the maximized window title and windows buttons in the panel
License: GPLv3+
Group: Graphical desktop/XFce
Url: https://gitlab.xfce.org/panel-plugins/xfce4-windowck-plugin
Packager: Xfce Team <xfce@packages.altlinux.org>

Vcs: https://gitlab.xfce.org/panel-plugins/xfce4-windowck-plugin.git
Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): meson rpm-macros-meson >= 1.3.1-alt1
BuildRequires: rpm-build-xfce4 xfce4-dev-tools
BuildRequires: libxfce4panel-gtk3-devel >= 4.18.0 libxfce4ui-gtk3-devel libxfce4util-devel libxfconf-devel
BuildRequires: libxfce4windowing-devel >= 4.20.6
BuildRequires: libgio-devel

Requires: xfce4-panel

%define _unpackaged_files_terminate_build 1

%description
Xfce panel plugin which allows to put the maximized window title and windows
buttons on the panel.

%prep
%setup
%patch -p1

%build
%meson
%meson_build -v

%install
%meson_install
%find_lang %name

%files -f %name.lang
%doc README.md AUTHORS NEWS
%_libdir/xfce4/panel/plugins/*.so
%_iconsdir/hicolor/48x48/apps/*.png
%_datadir/xfce4/panel/plugins/*.desktop
%_datadir/themes/Windowck*/

%changelog
* Thu Dec 24 2026 Mikhail Efremov <sem@altlinux.org> 0.6.2-alt1
- Updated to 0.6.2.

* Wed May 21 2025 Mikhail Efremov <sem@altlinux.org> 0.6.1-alt1
- Switched to meson build.
- Updated to 0.6.1.

* Thu Jan 09 2025 Mikhail Efremov <sem@altlinux.org> 0.5.2-alt1
- Updated to 0.5.2.

* Thu Oct 03 2024 Mikhail Efremov <sem@altlinux.org> 0.5.1-alt2
- Fixed build: added intltool to BR.

* Wed Nov 02 2022 Mikhail Efremov <sem@altlinux.org> 0.5.1-alt1
- Initial build.
