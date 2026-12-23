Name: xfce4-stopwatch-plugin
Version: 0.6.1
Release: alt1

Summary: Stopwatch plugin for the Xfce panel
License: BSD-2-Clause
Group: Graphical desktop/XFce
Url: https://docs.xfce.org/panel-plugins/xfce4-stopwatch-plugin
Packager: Xfce Team <xfce@packages.altlinux.org>

Vcs: https://gitlab.xfce.org/panel-plugins/xfce4-stopwatch-plugin.git
Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): meson rpm-macros-meson >= 1.3.1-alt1
BuildRequires: rpm-build-xfce4 xfce4-dev-tools
BuildRequires: libxfce4panel-gtk3-devel >= 4.18.0 libxfce4util-devel

Requires: xfce4-panel

%define _unpackaged_files_terminate_build 1

%description
The xfce-stopwatch-plugin is a panel plugin to keep track of elapsed time.
There are no ways to configure the plugin at this time, just add it to the
panel. The time elapsed will be saved when your panel quits and restored next
time it's running. If time was ticking, it will not start ticking again
automatically.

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
%_libdir/xfce4/panel/plugins/*
%_iconsdir/hicolor/*/apps/*.*
%_datadir/xfce4/panel/plugins/*.desktop

%changelog
* Wed Dec 23 2026 Mikhail Efremov <sem@altlinux.org> 0.6.1-alt1
- Updated to 0.6.1.

* Wed May 21 2025 Mikhail Efremov <sem@altlinux.org> 0.6.0-alt1
- Switched to meson build.
- Updated to 0.6.0.

* Thu Dec 26 2024 Mikhail Efremov <sem@altlinux.org> 0.5.2-alt1
- Updated to 0.5.2.

* Thu Oct 03 2024 Mikhail Efremov <sem@altlinux.org> 0.5.0-alt2
- Fixed build: added intltool to BR.

* Tue Jan 19 2021 Mikhail Efremov <sem@altlinux.org> 0.5.0-alt1
- Updated to 0.5.0.

* Wed Jun 03 2020 Mikhail Efremov <sem@altlinux.org> 0.4.0-alt1
- Added Vcs tag.
- Updated url.
- Updated to 0.4.0.

* Thu Dec 12 2019 Grigory Ustinov <grenka@altlinux.org> 0.3.1-alt2
- NMU: Fix license.

* Fri Jun 14 2019 Mikhail Efremov <sem@altlinux.org> 0.3.1-alt1
- Initial build.
