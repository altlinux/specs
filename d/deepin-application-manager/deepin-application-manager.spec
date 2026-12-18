%def_without clang
%def_enable check

%define repo dde-application-manager
%define _libexecdir %_prefix/libexec

Name: deepin-application-manager
Version: 6.3.1
Release: alt1

Summary: App manager for Deepin

License: LGPL-3.0-or-later
Group: Graphical desktop/Other
URL: https://github.com/linuxdeepin/dde-application-manager
VCS: https://github.com/linuxdeepin/dde-application-manager

# Source-url: https://github.com/linuxdeepin/dde-application-manager/archive/%version/%repo-%version.tar.gz
Source: %repo-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-build-ninja rpm-macros-dqt6
%if_enabled check
BuildRequires(pre): ctest
%endif
BuildRequires: cmake libgtest-devel libsystemd-devel python3-module-setuptools dqt6-base-devel dqt6-wayland-devel dtk6-common-devel libdtk6core-devel treeland-protocols libwayland-server-devel libwayland-egl-devel
BuildRequires: vulkan-headers libdqt6-concurrent
%if_with clang
BuildRequires: clang-devel
%else
BuildRequires: gcc-c++
%endif

Requires: libdqt6-core = %_dqt6_version
Requires: libdqt6-waylandclient = %_dqt6_version

%description
%summary.

%package devel
Summary: Development package for %repo
Group: Development/C++
Requires: %name = %EVR

%description devel
The package provides development files for %repo.

%prep
%setup -n %repo-%version
%autopatch -p1

%build
%if_with clang
export CC="clang"
export CXX="clang++"
export AR="llvm-ar"
export NM="llvm-nm"
export READELF="llvm-readelf"
%endif

%DQ6build \
  -DCMAKE_INSTALL_SYSCONFDIR=%_sysconfdir \
#

%install
%DQ6install

# don't use dpkg
rm -rf %buildroot%_sysconfdir/dpkg/dpkg.cfg.d/am-update-hook

%if_enabled check
%check
%ctest --test-dir BUILD
%endif

%files
%doc LICENSE README*.md debian/changelog
%_bindir/%repo
%_bindir/dde-am
%_bindir/app-identifier
%dir %_libexecdir/deepin/
%dir %_libexecdir/deepin/application-manager/
%_libexecdir/deepin/application-manager/app-launch-helper
%_libexecdir/deepin/application-manager/app-update-notifier
%_libexecdir/deepin/application-manager/dde-autostart
%dir %_libexecdir/%repo/
%_libexecdir/%repo/debFix.sh
%_unitdir/org.desktopspec.ApplicationUpdateNotifier1.service
%_userunitdir/org.desktopspec.ApplicationManager1.service
%_userunitdir/dde-autostart*.service
%dir %_userunitdir/dde-session-pre.target.wants/
%_userunitdir/dde-session-pre.target.wants/org.desktopspec.ApplicationManager1.service
%dir %_userunitdir/app-DDE-.service.d/
%_userunitdir/app-DDE-.service.d/override.conf
%dir %_userunitdir/dde-session.target.wants/
%_userunitdir/dde-session.target.wants/dde-autostart.service
%_datadir/dbus-1/system-services/org.desktopspec.ApplicationUpdateNotifier1.service
%_datadir/dbus-1/system.d/org.desktopspec.ApplicationUpdateNotifier1.conf
%_datadir/dbus-1/services/org.desktopspec.ApplicationManager1.service
%_datadir/bash-completion/completions/dde-am
%dir %_datadir/%repo/
%_datadir/%repo/org.desktopspec.*.xml
%dir %_datadir/deepin/
%dir %_datadir/deepin/%repo/
%dir %_datadir/deepin/%repo/hooks.d/
%_datadir/deepin/%repo/hooks.d/2-debFix.json
%dir %_datadir/dsg/
%dir %_datadir/dsg/configs/
%dir %_datadir/dsg/configs/org.deepin.dde.application-manager/
%_datadir/dsg/configs/org.deepin.dde.application-manager/*.json

%files devel
%dir %_libdir/cmake/DDEApplicationManager/
%_libdir/cmake/DDEApplicationManager/DDEApplicationManagerConfig.cmake

%changelog
* Fri Dec 18 2026 Leontiy Volodin <lvol@altlinux.org> 6.3.1-alt1
- New version 6.3.1.

* Wed Dec 16 2026 Leontiy Volodin <lvol@altlinux.org> 6.3.0-alt1
- New version 6.3.0.

* Tue Dec 08 2026 Leontiy Volodin <lvol@altlinux.org> 6.2.2-alt1
- New version 6.2.2.

* Thu Nov 05 2026 Leontiy Volodin <lvol@altlinux.org> 1.2.63-alt1
- New version 1.2.63.

* Thu Feb 26 2026 Leontiy Volodin <lvol@altlinux.org> 1.2.45-alt1
- New version 1.2.45.

* Mon Dec 29 2025 Leontiy Volodin <lvol@altlinux.org> 1.2.42-alt1
- New version 1.2.42.

* Thu Dec 25 2025 Leontiy Volodin <lvol@altlinux.org> 1.2.41-alt1
- New version 1.2.41.

* Fri Dec 12 2025 Leontiy Volodin <lvol@altlinux.org> 1.2.39-alt1
- New version 1.2.39.
- Enabled check.

* Tue Dec 02 2025 Leontiy Volodin <lvol@altlinux.org> 1.2.38-alt1
- New version 1.2.38.

* Wed Oct 29 2025 Leontiy Volodin <lvol@altlinux.org> 1.2.36-alt1
- New version 1.2.36.

* Fri Oct 03 2025 Leontiy Volodin <lvol@altlinux.org> 1.2.35-alt1
- New version 1.2.35.

* Thu Jul 31 2025 Leontiy Volodin <lvol@altlinux.org> 1.2.33-alt1
- New version 1.2.33.

* Wed Mar 05 2025 Leontiy Volodin <lvol@altlinux.org> 1.2.25-alt1
- New version 1.2.25.

* Mon Dec 23 2024 Leontiy Volodin <lvol@altlinux.org> 1.2.20.0.1.bd25-alt1
- New version 1.2.20-1-gbd25c2c.
- Added vcs tag.

* Mon Oct 21 2024 Leontiy Volodin <lvol@altlinux.org> 1.2.14-alt1
- New version 1.2.14.

* Wed Oct 02 2024 Leontiy Volodin <lvol@altlinux.org> 1.2.4.0.1.g6096-alt3
- Built with separate qt6 (ALT #48138).

* Thu Jul 04 2024 Leontiy Volodin <lvol@altlinux.org> 1.2.4.0.1.g6096-alt2
- Applied usrmerge.

* Mon Apr 22 2024 Leontiy Volodin <lvol@altlinux.org> 1.2.4.0.1.g6096-alt1
- New version 1.2.4-1-g6096.

* Fri Apr 05 2024 Leontiy Volodin <lvol@altlinux.org> 1.2.2.0.2.d541-alt1
- New version 1.2.2-2-gd541c43.
- Switched to dtk6 by upstream.

* Fri Mar 29 2024 Leontiy Volodin <lvol@altlinux.org> 1.2.1-alt1
- New version 1.2.1.

* Mon Mar 25 2024 Leontiy Volodin <lvol@altlinux.org> 1.2.0.0.5.b504-alt1
- New version 1.2.0-5-gb504363.

* Thu Mar 07 2024 Leontiy Volodin <lvol@altlinux.org> 1.1.9-alt1
- New version 1.1.9.

* Tue Jan 30 2024 Leontiy Volodin <lvol@altlinux.org> 1.1.8-alt1
- New version 1.1.8.

* Tue Jan 16 2024 Leontiy Volodin <lvol@altlinux.org> 1.1.7-alt1
- New version 1.1.7.
- Updated license tag.

* Fri Dec 15 2023 Leontiy Volodin <lvol@altlinux.org> 1.1.4.0.1.b75b-alt1
- Initial build for ALT Sisyphus.
