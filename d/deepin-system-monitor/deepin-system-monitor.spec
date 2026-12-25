%define _libexecdir %_prefix/lib
%define _unitdir %_prefix/lib/systemd/system

%def_disable clang

Name: deepin-system-monitor
Version: 6.5.53
Release: alt1

Summary: A more user-friendly system monitor

License: GPL-3.0+
Group: Monitoring
URL: https://github.com/linuxdeepin/deepin-system-monitor
VCS: https://github.com/linuxdeepin/deepin-system-monitor

# Source-url: https://github.com/linuxdeepin/deepin-system-monitor/archive/%version/%name-%version.tar.gz
Source: %name-%version.tar
Patch0: %name-%version-%release.patch
Patch1: deepin-system-monitor-6.0.12-alt-fix-build-gcc13.patch
Patch2: deepin-system-monitor-6.5.51-alt-fix-build-ppc64le.patch

BuildRequires(pre): rpm-build-ninja rpm-build-xdg desktop-file-utils rpm-macros-dqt6
# Automatically added by buildreq on Thu Mar 13 2025
# optimized out: cmake cmake-modules dqt6-base-devel dqt6-tools gcc-c++ glibc-kernheaders-generic glibc-kernheaders-x86 icu-utils libdouble-conversion3 libdqt6-concurrent libdqt6-core libdqt6-dbus libdqt6-gui libdqt6-network libdqt6-printsupport libdqt6-svg libdqt6-waylandclient libdqt6-widgets libdqt6-xml libdtk6core-devel libdtk6gui-devel libdtk6log-devel libglvnd-devel libgpg-error libicu-devel libp11-kit libpolkit-qt6-agent libpolkit-qt6-core libpolkit-qt6-gui libsasl2-3 libssl-devel libstartup-notification libstdc++-devel libwayland-client libwayland-cursor libxcb-devel libxcbutil-icccm libxkbcommon-devel ninja-build perl perl-Config-Tiny perl-Encode perl-XML-LibXML perl-parent pkg-config python3 python3-base sh5 vulkan-headers
BuildRequires: dde-dock-devel deepin-gettext-tools dqt6-svg-devel dqt6-tools-devel dqt6-declarative-devel dtk6-common-devel libXext-devel libcups-devel libdtk6widget-devel libnl-devel libpcap-devel libpolkitqt6-dqt6-devel libudev-devel libxcbutil-icccm-devel libwayland-client-devel
BuildRequires: libdqt6-concurrent vulkan-headers libicu-devel libdqt6-quick

%if_enabled clang
BuildRequires: clang-devel
BuildRequires: lld-devel
%else
BuildRequires: gcc-c++
%endif

%description
%summary.

%prep
%setup
%autopatch -p1
sed -i 's|lib/dde-dock/plugins|%_lib/dde-dock/plugins|g' \
  $(find ./ -name "CMakeLists.txt")

%build
%if_enabled clang
%define optflags_lto -flto=thin
export CC=clang
export CXX=clang++
export LDFLAGS="-fuse-ld=lld $LDFLAGS"
%endif
%DQ6build \
    -DLIB_DESTINATION=%_lib \
    -DLIB_INSTALL_DIR=%_libdir \
    -DCMAKE_INSTALL_SYSCONFDIR=%_sysconfdir \
    -DUSE_DEEPIN_WAYLAND=ON \
    -DVERSION=%version

%install
%DQ6install
%find_lang --with-qt --output=%name.lang %name %{name}-plugin %{name}-plugin-popup %{name}-dde-shell-plugin

%check
desktop-file-validate %buildroot%_desktopdir/%name.desktop ||:

%files -f %name.lang
%doc README.md
%doc LICENSE
%doc debian/changelog
%_bindir/%name
%_bindir/%name-server
%_bindir/%name-plugin-popup
%_datadir/polkit-1/actions/com.deepin.pkexec.deepin-system-monitor.policy
%_datadir/polkit-1/actions/org.deepin.deepin-system-monitor-system-server.policy
%_desktopdir/%name.desktop
%dir %_libdir/dde-dock/
%dir %_libdir/dde-dock/plugins/
%_libdir/dde-dock/plugins/libdeepin-system-monitor-plugin.so
%_libdir/dde-dock/plugins/libsystem-monitor.so
%dir %_datadir/dde-dock/
%dir %_datadir/dde-dock/icons/
%dir %_datadir/dde-dock/icons/dcc-setting/
%_datadir/dde-dock/icons/dcc-setting/dcc-system-monitor.dci
%dir %_libdir/deepin-service-manager/
%_libdir/deepin-service-manager/libdeepin-system-monitor-daemon.so
%_datadir/dbus-1/services/com.deepin.SystemMonitorPluginPopup.service
%_datadir/dbus-1/services/com.deepin.SystemMonitorServer.service
%_datadir/dbus-1/system-services/org.deepin.SystemMonitorSystemServer.service
%_datadir/dbus-1/system.d/org.deepin.SystemMonitorSystemServer.conf
# package translations outside %%find_lang
%dir %_datadir/%name/
%dir %_datadir/%name/translations/
%_datadir/%name/translations/%name.qm
%dir %_datadir/%name-plugin/
%dir %_datadir/%name-plugin/translations/
%_datadir/%name-plugin/translations/%name-plugin.qm
%dir %_datadir/%name-plugin-popup/
%dir %_datadir/%name-plugin-popup/translations/
%dir %_datadir/%name-dde-shell-plugin/
%dir %_datadir/%name-dde-shell-plugin/translations/
%_datadir/%name-dde-shell-plugin/translations/%name-dde-shell-plugin.qm
# ---
%_datadir/glib-2.0/schemas/com.deepin.dde.dock.module.system-monitor.gschema.xml
%dir %_datadir/deepin-service-manager/
%dir %_datadir/deepin-service-manager/user/
%_datadir/deepin-service-manager/user/deepin-system-monitor-daemon.json
%dir %_datadir/deepin-service-manager/other/
%_datadir/deepin-service-manager/other/deepin-system-monitor-system-server.json
%dir %_datadir/dsg/
%dir %_datadir/dsg/configs/
%dir %_datadir/dsg/configs/org.deepin.system-monitor/
%_datadir/dsg/configs/org.deepin.system-monitor/org.deepin.system-monitor.main.json
%_datadir/dsg/configs/org.deepin.system-monitor/org.deepin.system-monitor.daemon.json
%_datadir/dsg/configs/org.deepin.system-monitor/org.deepin.system-monitor.json
%_datadir/dsg/configs/org.deepin.system-monitor/org.deepin.system-monitor.plugin.json
%_datadir/dsg/configs/org.deepin.system-monitor/org.deepin.system-monitor.plugin.popup.json
%_datadir/dsg/configs/org.deepin.system-monitor/org.deepin.system-monitor.server.json
%dir %_datadir/deepin-manual/
%dir %_datadir/deepin-manual/manual-assets/
%dir %_datadir/deepin-manual/manual-assets/application/
%dir %_datadir/deepin-manual/manual-assets/application/%name/
%_datadir/deepin-manual/manual-assets/application/%name/system-monitor/
%dir %_libexecdir/deepin-daemon/
%_libexecdir/deepin-daemon/deepin-system-monitor-system-server
%_unitdir/deepin-system-monitor-system-server.service
%dir %_datadir/deepin-log-viewer/
%dir %_datadir/deepin-log-viewer/deepin-log.conf.d/
%_datadir/deepin-log-viewer/deepin-log.conf.d/org.deepin.system-monitor.json

%changelog
* Fri Dec 25 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.53-alt1
- New version 6.5.53.

* Mon Dec 07 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.51-alt1
- New version 6.5.51.

* Thu Nov 12 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.49-alt1
- New version 6.5.49.
- Cleanup spec.

* Wed Oct 21 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.48-alt1
- New version 6.5.48.

* Tue Oct 06 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.47-alt1
- New version 6.5.47.

* Fri Jul 31 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.46-alt1
- New version 6.5.46.

* Fri Jun 05 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.45-alt1
- New version 6.5.45.

* Thu May 14 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.42-alt1
- New version 6.5.42.

* Thu Mar 19 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.39-alt1
- New version 6.5.39.

* Wed Mar 04 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.38-alt1
- New version 6.5.38.
- Fixed build on shrinked dqt6.
- Built on separate polkit-qt6 (no qt6).

* Tue Jan 27 2026 Leontiy Volodin <lvol@altlinux.org> 6.5.37-alt2
- Fixed build on dtk 6.7.31.

* Wed Dec 10 2025 Leontiy Volodin <lvol@altlinux.org> 6.5.37-alt1
- New version 6.5.37.

* Thu Nov 20 2025 Leontiy Volodin <lvol@altlinux.org> 6.5.36-alt1
- New version 6.5.36.

* Mon Oct 27 2025 Leontiy Volodin <lvol@altlinux.org> 6.5.35-alt1
- New version 6.5.35.

* Tue Sep 23 2025 Leontiy Volodin <lvol@altlinux.org> 6.5.33-alt1
- New version 6.5.33.

* Fri Aug 08 2025 Leontiy Volodin <lvol@altlinux.org> 6.5.27-alt1
- New version 6.5.27.

* Thu Jul 17 2025 Leontiy Volodin <lvol@altlinux.org> 6.5.24-alt1
- New version 6.5.24.

* Thu Apr 17 2025 Leontiy Volodin <lvol@altlinux.org> 6.5.10-alt1
- New version 6.5.10.

* Thu Mar 13 2025 Leontiy Volodin <lvol@altlinux.org> 6.5.8-alt1
- New version 6.5.8.
- Switched to dqt6.

* Thu Oct 31 2024 Leontiy Volodin <lvol@altlinux.org> 6.5.2-alt1
- New version 6.5.2.
- Added vcs tag.
- Fixed build with gcc14.

* Thu May 30 2024 Leontiy Volodin <lvol@altlinux.org> 6.0.20-alt1
- New version 6.0.20.
- Built via separate qt5 instead system (ALT #48138).

* Thu Mar 21 2024 Leontiy Volodin <lvol@altlinux.org> 6.0.16.0.2.2e9c-alt1
- New version 6.0.16-2-g2e9c86bc.

* Mon Jan 29 2024 Leontiy Volodin <lvol@altlinux.org> 6.0.12.0.3.63f2-alt1
- New version 6.0.12-3-g63f26873.

* Tue Oct 31 2023 Leontiy Volodin <lvol@altlinux.org> 6.0.4-alt2
- Fixed build with procps.
- Cleanup BRs.

* Sat Feb 04 2023 Leontiy Volodin <lvol@altlinux.org> 6.0.4-alt1
- New version (6.0.4).
- Removed old patches.
- Fixed build with dtkcore and dtkgui 5.6.4.
- Enabled dwayland support.

* Mon Jan 09 2023 Leontiy Volodin <lvol@altlinux.org> 6.0.3-alt1
- New version (6.0.3).
- Upstream:
  + feat: The insertion in the task column does not show by default.
- Patches:
  + revert: The service start method cannot be modified.
  + revert: Fix build without dwayland.

* Thu Dec 15 2022 Leontiy Volodin <lvol@altlinux.org> 5.9.32-alt1
- New version (5.9.32).

* Thu Feb 10 2022 Leontiy Volodin <lvol@altlinux.org> 5.9.4-alt1
- New version (5.9.4).

* Wed Jun 30 2021 Leontiy Volodin <lvol@altlinux.org> 5.8.8-alt1
- New version (5.8.8).

* Wed May 19 2021 Arseny Maslennikov <arseny@altlinux.org> 5.8.6-alt1.1
- NMU: spec: adapted to new cmake macros.

* Tue May 18 2021 Leontiy Volodin <lvol@altlinux.org> 5.8.6-alt1
- New version (5.8.6) with rpmgs script.

* Thu Apr 08 2021 Leontiy Volodin <lvol@altlinux.org> 5.8.0.27-alt1
- New version (5.8.0.27) with rpmgs script.

* Tue Mar 09 2021 Leontiy Volodin <lvol@altlinux.org> 5.8.0.9-alt1
- New version (5.8.0.9) with rpmgs script.

* Fri Dec 04 2020 Leontiy Volodin <lvol@altlinux.org> 5.8.0.7-alt1
- New version (5.8.0.7) with rpmgs script.
- Fixed build with gcc10.

* Tue Nov 17 2020 Leontiy Volodin <lvol@altlinux.org> 5.8.0.4-alt1
- New version (5.8.0.4) with rpmgs script.

* Fri Oct 09 2020 Leontiy Volodin <lvol@altlinux.org> 5.8.0.1-alt1
- New version (5.8.0.1) with rpmgs script.

* Fri Jul 31 2020 Leontiy Volodin <lvol@altlinux.org> 5.6.12-alt1
- Initial build for ALT Sisyphus (thanks fedora and archlinux for this spec).
