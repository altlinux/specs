Name: deepin-shortcut-viewer
Version: 5.5.7
Release: alt1

Summary: Deepin Shortcut Viewer

License: GPL-3.0+
Group: Graphical desktop/Other
Url: https://github.com/linuxdeepin/deepin-shortcut-viewer
VCS: https://github.com/linuxdeepin/deepin-shortcut-viewer

# Source-url: https://github.com/linuxdeepin/deepin-shortcut-viewer/archive/%version/%name-%version.tar.gz
Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-dqt6
BuildRequires: cmake dqt6-base-devel libcups-devel dtk6-common-devel libdtk6widget-devel libwayland-client-devel treeland-protocols

Requires: libdqt6-waylandclient = %_dqt6_version

%description
The program displays a shortcut key window when a JSON data is passed.

%prep
%setup
%patch -p1

%build
export CPLUS_INCLUDE_PATH="\
%_dqt6_headerdir/QtWaylandClient/%_dqt6_version/QtWaylandClient:\
%_dqt6_headerdir/QtWaylandClient/%_dqt6_version:\
%_dqt6_headerdir/QtWaylandGlobal/%_dqt6_version:\
%_dqt6_headerdir/QtGui/%_dqt6_version/QtGui:\
%_dqt6_headerdir/QtGui/%_dqt6_version:\
%_dqt6_headerdir/QtCore/%_dqt6_version:\
"$CPLUS_INCLUDE_PATH
%DQ6build

%install
%DQ6install

%files
%doc README.md
%doc LICENSE
%doc debian/changelog
%_bindir/%name

%changelog
* Wed Dec 16 2026 Leontiy Volodin <lvol@altlinux.org> 5.5.7-alt1
- New version 5.5.7.

* Tue Jan 27 2026 Leontiy Volodin <lvol@altlinux.org> 5.5.6-alt1
- New version 5.5.6.
- Fixed build on dtk 6.7.31.

* Wed Jan 14 2026 Leontiy Volodin <lvol@altlinux.org> 5.5.5-alt1
- New version 5.5.5.

* Thu Dec 11 2025 Leontiy Volodin <lvol@altlinux.org> 5.5.3-alt1
- New version 5.5.3.

* Tue Feb 04 2025 Leontiy Volodin <lvol@altlinux.org> 5.5.2-alt1
- New version 5.5.2.
- Added vcs tag.
- Switched to dqt6.

* Mon May 27 2024 Leontiy Volodin <lvol@altlinux.org> 5.0.9-alt2
- Built via separate qt5 instead system (ALT #48138).

* Tue Apr 09 2024 Leontiy Volodin <lvol@altlinux.org> 5.0.9-alt1
- New version 5.0.9.

* Thu Dec 15 2022 Leontiy Volodin <lvol@altlinux.org> 5.0.7-alt1
- New version (5.0.7).
- Upstream:
  + fix: Display problem of shortcut-viewer.

* Wed Jul 13 2022 Leontiy Volodin <lvol@altlinux.org> 5.0.6-alt1
- New version (5.0.6).
- Upstream:
  + Title: fix Wayland Environmental Calendar-New Schedule Window
  Title/Control Center-Cloud Account Logging Window Title/Open an application,
  the fast key window headings popped are not Hanized.
  + fix: The fast key window will not automatically close and affect
  other applications.
  + chore: Code optimization.

* Wed Apr 28 2021 Leontiy Volodin <lvol@altlinux.org> 5.0.3-alt1
- New version (5.0.3) with rpmgs script.

* Fri Jul 31 2020 Leontiy Volodin <lvol@altlinux.org> 5.0.2-alt1
- Initial build for ALT Sisyphus (thanks fedora for this spec).
