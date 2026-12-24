%define rname discover

%ifarch armh
%def_disable fwupd
%else
%def_enable fwupd
%endif
#
%def_enable snap
%def_disable ostree
%def_enable stplr
#
%ifarch %qt6_qtwebengine_arches
%def_enable qtwebengine
%else
%def_disable qtwebengine
%endif

%define sover 6
%define libdiscovercommon libdiscovercommon%sover
%define libdiscovernotifiers libdiscovernotifiers%sover
%define stplr_backend_ver 0.1.4

Name: plasma-%rname
Version: 6.7.6
Release: alt4
%K6init no_altplace

Group: System/Configuration/Packaging
Summary: KDE Software Center
Url: http://www.kde.org
License: GPL-2.0-or-later

Provides: plasma5-discover = %EVR
Obsoletes: plasma5-discover < %EVR

Requires: %name-core
Requires: %name-packagekit

Source: %rname-%version.tar
Source1: env-flatpak.sh
Source2: env-snap.sh
Source10: ru-override-plasma-discover.po
Source11: ru-add-libdiscover.po
Source12: plasma-discover-stplr-%stplr_backend_ver.tar
# ALT
Patch1: alt-offline-updates.patch
Patch2: alt-pk-refresh-timer.patch
Patch3: alt-discover-update-all-packages-from-appstream.patch
Patch4: alt-hide-reviews.patch
Patch5: alt-soversion.patch
Patch6: alt-fix-status-after-transaction.patch
Patch7: alt-pk-disable-launch.patch
#
Patch11: alt-hide-autoreboot.patch
Patch12: alt-send-interactive.patch
Patch13: alt-ghns-auth.patch
Patch14: alt-ui-remove-disttag.patch
Patch15: alt-highlight-removed.patch
Patch16: alt-fix-size-markdown-text.patch
Patch17: alt-beautify-changelog.patch
Patch18: alt-notify-small-amount-free-space.patch
Patch19: alt-3dparty-warning.patch
Patch20: alt-fix-displayed-local-details.patch
Patch21: alt-add-maintainer-detail.patch
Patch22: alt-xdg-current-desktop.patch
Patch23: alt-add-stplr-dbus.patch
Patch24: alt-add-launch-app-on-btn-click.patch
Patch25: alt-add-packagekit-error-details-translation.patch
Patch26: alt-fix-search-reset-on-tab-switch.patch

BuildRequires(pre): rpm-build-kf6 rpm-macros-qt6-webengine
BuildRequires: libvulkan-devel
BuildRequires: libssl-devel qt6-declarative-devel
BuildRequires: qcoro6-devel
BuildRequires: desktop-file-utils
BuildRequires: pkgconfig(libmarkdown)
%if_enabled qtwebengine
#BuildRequires: qt6-webengine-devel
BuildRequires: qt6-webview-devel
%endif
%if_enabled fwupd
BuildRequires: pkgconfig(fwupd)
%endif
%if_enabled snap
BuildRequires: snapd-qt-2-devel
%endif
%if_enabled ostree
BuildRequires: libostree-devel rpm-ostree-devel
%endif
BuildRequires: packagekit-qt6-devel
BuildRequires: libappstream-qt6-devel
BuildRequires: libflatpak-devel
BuildRequires: extra-cmake-modules kf6-karchive-devel kf6-kcrash-devel kf6-kdbusaddons-devel kf6-ki18n-devel kf6-kio-devel
BuildRequires: kf6-kirigami-devel kf6-kirigami-addons-devel
BuildRequires: kf6-kitemmodels-devel kf6-knewstuff-devel kf6-knotifications-devel kf6-kpackage-devel
BuildRequires: kf6-kdeclarative-devel kf6-kcmutils-devel kf6-kidletime-devel
BuildRequires: kf6-purpose-devel kf6-kstatusnotifieritem-devel kf6-kiconthemes-devel

%description
KDE and Plasma resources management GUI.

%package maxi
Summary: Plasma Discover maximum package
Group: System/Configuration/Packaging
Requires: %name
Requires: %name-kns
Requires: %name-flatpak
%if_enabled fwupd
Requires: %name-fwupd
%endif
%if_enabled snap
Requires: %name-snap
%endif
%if_enabled stplr
Requires: %name-stplr
%endif
%description maxi
Plasma Discover maximum package.

%package core
Summary: Plasma Discover core files
Group: System/Configuration/Packaging
Requires: %name-common
Requires: kf6-kirigami kf6-purpose appstream-data
#Requires: plasma-runtime
Provides: plasma5-discover-core = %EVR
Obsoletes: plasma5-discover-core < %EVR
%description core
Plasma Discover core files.

%package common
Summary: %name common package
Group: System/Configuration/Other
#BuildArch: noarch
Requires: kde-common
Provides: plasma5-discover-common = %EVR
Obsoletes: plasma5-discover-common < %EVR
%description common
%name common package

%package devel
Group: Development/KDE and QT
Summary: Development files for %name
Requires: %name-common >= %EVR
Conflicts: plasma5-discover-devel < %EVR
%description devel
The %name-devel package contains libraries and header files for
developing applications that use %name.

%package kns
Summary: Plasma Discover KDE New Stuff support
Group: System/Configuration/Packaging
Requires: %name-core
Provides: plasma5-discover-kns = %EVR
Obsoletes: plasma5-discover-kns < %EVR
%description kns
Integrates  KDE New Stuff into Discover.

%package flatpak
Summary: Plasma Discover flatpak support
Group: System/Configuration/Packaging
Requires: %name-core
Requires: flatpak xdg-desktop-portal-kde flatpak-kcm
Provides: plasma5-discover-flatpak = %EVR
Obsoletes: plasma5-discover-flatpak < %EVR
%description flatpak
Integrates Flatpak applications into Discover.

%if_enabled snap
%package snap
Summary: Plasma Discover flatpak support
Group: System/Configuration/Packaging
Requires: %name-core
Requires: snapd
Provides: plasma5-discover-snap = %EVR
Obsoletes: plasma5-discover-snap < %EVR
%description snap
Integrates Snap applications into Discover.
%endif

%package fwupd
Summary: Plasma Discover fwupd support
Group: System/Configuration/Packaging
Requires: %name-core
Requires: fwupd
Provides: plasma5-discover-fwupd = %EVR
Obsoletes: plasma5-discover-fwupd < %EVR
%description fwupd
Integrates Fwupd firmware updater into Discover.

%if_enabled stplr
%package stplr
Summary: Plasma Discover stplr support
Group: System/Configuration/Packaging
Requires: %name-core
Requires: stplr-dbus
%description stplr
Integrates Stapler applications into Discover.
%endif

%package packagekit
Summary: Plasma Discover PackageKit support
Group: System/Configuration/Packaging
Requires: %name-core
Requires: packagekit
Provides: plasma5-discover-packagekit = %EVR
Obsoletes: plasma5-discover-packagekit < %EVR
%description packagekit
Integrates PackageKit package manager into Discover.

%package -n %libdiscovercommon
Group: System/Libraries
Summary: KF6 library
Requires: %name-common >= %EVR
%description -n %libdiscovercommon
KF6 library

%package -n %libdiscovernotifiers
Group: System/Libraries
Summary: KF6 library
Requires: %name-common >= %EVR
%description -n %libdiscovernotifiers
KF6 library


%prep
%setup -n %rname-%version
tar xvf %SOURCE12 \
    --transform="s,^StplrBackend/src,StplrBackend/," \
    -C libdiscover/backends StplrBackend/src

%patch1 -p1
%patch2 -p1
#%patch3 -p2 -b .upd-appstream
%patch4 -p1
%patch5 -p1
%patch6 -p1
#%patch7 -p1 -b .pk-disable-launch
#
#%patch11 -p1 -b .autoreboot
%patch12 -p1
%patch13 -p1
%patch14 -p1
%patch15 -p1
%patch16 -p1
%patch17 -p1
%patch18 -p1
%patch19 -p1
%patch20 -p1
%patch21 -p1
%patch22 -p1
%patch23 -p1
%patch24 -p1
%patch25 -p1
%patch26 -p1

if [ -d %_libdir/cmake/AppStreamQt6 -a ! -d %_libdir/cmake/AppStreamQt ] ; then
    mkdir -p cmake/AppStreamQt/
    for f in %_libdir/cmake/AppStreamQt6/*.cmake ; do
	ln -s $f cmake/AppStreamQt/`basename "$f" | sed 's|6||'`
    done
    ln -s %_includedir/AppStreamQt6 libdiscover/AppStreamQt
fi

# fix missing header
for d in libdiscover/backends/SnapBackend libdiscover/backends/SnapBackend/libsnapclient
do
    mkdir -p $d/Snapd/
    cat >$d/Snapd/Notice <<__EOF__
#include <Snapd/notice.h>
__EOF__
done

msgcat --use-first %SOURCE10 po/ru/plasma-discover.po > po/ru/plasma-discover.po.tmp
cat po/ru/plasma-discover.po.tmp >po/ru/plasma-discover.po
rm -f po/ru/plasma-discover.po.tmp

msgcat %SOURCE11 po/ru/libdiscover.po > po/ru/libdiscover.po.tmp
cat po/ru/libdiscover.po.tmp >po/ru/libdiscover.po
rm -f po/ru/libdiscover.po.tmp

cat >> libdiscover/backends/CMakeLists.txt <<EOF
option(BUILD_StplrBackend "Build Stapler support." "ON")
if (BUILD_StplrBackend AND AppStreamQt_FOUND)
    add_subdirectory(StplrBackend)
endif()
EOF

%build
%K6build \
    -DAppStreamQt_DIR:PATH=$PWD/cmake/AppStreamQt \
    -DSnapd_DIR:PATH=%_libdir/cmake/Snapd2 \
    #

%install
%K6install
mv %buildroot/%_libdir/plasma-discover/lib*.so* %buildroot/%_libdir/

%K6install_move data libdiscover kpackage

mkdir -p %buildroot/%_K6xdgconf/plasma-workspace/env/
install -m 0755 %SOURCE1 %buildroot/%_K6xdgconf/plasma-workspace/env/%{name}-flatpak.sh
install -m 0755 %SOURCE2 %buildroot/%_K6xdgconf/plasma-workspace/env/%{name}-snap.sh

for f in %buildroot/%_K6xdgapp/org.kde.discover*.desktop ; do
    desktop-file-install --mode=0755 --dir %buildroot/%_K6xdgapp \
	--remove-key="X-DocPath" \
	$f
done
desktop-file-install --mode=0644 --dir %buildroot/%_K6start \
	--add-only-show-in="KDE;XFCE;" \
	--remove-key="X-KDE-autostart-phase" \
	%buildroot/%_K6start/org.kde.discover.notifier.desktop

%find_lang %name --with-kde --all-name

%files
%files maxi

%files common -f %name.lang
%doc LICENSES/*
%dir %_K6data/libdiscover/
%dir %_K6data/libdiscover/categories/
%dir %_K6plug/discover-notifier/
%dir %_K6plug/discover/
%_datadir/qlogging-categories6/*.*categories
%_K6icon/*/*/apps/plasmadiscover.*

%files core
%_K6bin/*
%_K6libexecdir/DiscoverNotifier
%_K6xdgapp/org.kde.discover.desktop
%_K6xdgapp/org.kde.discover.urlhandler.desktop
%_K6xdgapp/org.kde.discover.notifier.desktop
%_K6xdgapp/kcm_updates.desktop
%_K6start/org.kde.discover.notifier.desktop
%_K6notif/*.notifyrc
%_datadir/metainfo/org.kde.discover.appdata.xml
#
%_K6plug/plasma/kcms/systemsettings/kcm_updates.so
%_K6data/kxmlgui?/plasmadiscover/

%files kns
%_K6plug/discover/kns-backend.so

%files packagekit
%_K6plug/discover/packagekit-backend.so
%_K6plug/discover-notifier/DiscoverPackageKitNotifier.so
%_K6data/libdiscover/categories/packagekit-backend-categories.xml
%_datadir/metainfo/org.kde.discover.packagekit.appdata.xml

%files flatpak
%config(noreplace) %_K6xdgconf/plasma-workspace/env/*flatpak*.sh
%_K6plug/discover/flatpak-backend.so
%_datadir/metainfo/org.kde.discover.flatpak.appdata.xml
%_K6plug/discover-notifier/FlatpakNotifier.so
%_K6data/libdiscover/categories/flatpak-backend-categories.xml
%_K6xdgapp/*discover*flatpak*.desktop
%_K6icon/*/*/apps/*flatpak*.*

%if_enabled snap
%files snap
%config(noreplace) %_K6xdgconf/plasma-workspace/env/*snap*.sh
%_K6plug/discover/snap-backend.so
%_K6libexecdir/discover/SnapMacaroonDialog
%_K6exec/kauth/libsnap_helper
%_K6dbus_sys_srv/org.kde.discover.libsnapclient.service
%_K6xdgapp/*discover*snap*.desktop
%_K6dbus/system.d/org.kde.discover.libsnapclient.conf
%_datadir/metainfo/org.kde.discover.snap.appdata.xml
#%_K6data/libdiscover/categories/snap-backend-categories.xml
%_datadir/polkit-1/actions/org.kde.discover.libsnapclient.policy
%_K6icon/*/*/apps/*snapdiscover*.*
%endif

%if_enabled fwupd
%files fwupd
%_K6plug/discover/fwupd-backend.so
%endif

%if_enabled stplr
%files stplr
%_K6plug/discover/stplr-backend.so
%_datadir/metainfo/org.kde.discover.stplr.appdata.xml
%endif

%files -n %libdiscovercommon
%_K6lib/libDiscoverCommon.so.%sover
%_K6lib/libDiscoverCommon.so.*
%files -n %libdiscovernotifiers
%_K6lib/libDiscoverNotifiers.so.%sover
%_K6lib/libDiscoverNotifiers.so.*

%changelog
* Thu Dec 24 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 6.7.6-alt4
- fix applying translation to popup notification

* Tue Dec 22 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 6.7.6-alt3
- reset search query and results on tab switch (closes: 61723)

* Thu Nov 19 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 6.7.6-alt2
- translate update failure pop-up notification string

* Thu Nov 05 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.6-alt1
- new version

* Tue Nov 03 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 6.7.5-alt4
- fix infinite update loading loop when using the Stapler backend

* Tue Oct 27 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 6.7.5-alt3
- import Stapler backend

* Wed Sep 16 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 6.7.5-alt2
- fix incorrect stripping of DistTag from the package version (closes: 60550)

* Fri Sep 11 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.5-alt1
- new version

* Tue Aug 04 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.4-alt1
- new version

* Wed Jul 15 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.3-alt1
- new version

* Wed Jul 08 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.2-alt2
- restore 3dpathy software warning

* Wed Jul 01 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.2-alt1
- new version

* Mon Jun 29 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.1-alt1
- new version

* Tue May 12 2026 Sergey V Turchin <zerg@altlinux.org> 6.6.5-alt1
- new version

* Fri Apr 10 2026 Sergey V Turchin <zerg@altlinux.org> 6.6.4-alt2
- drop alt-keep-focus.patch

* Thu Apr 09 2026 Sergey V Turchin <zerg@altlinux.org> 6.6.4-alt1
- new version

* Mon Mar 30 2026 Sergey V Turchin <zerg@altlinux.org> 6.6.3-alt1
- new version

* Wed Mar 11 2026 Sergey V Turchin <zerg@altlinux.org> 6.5.6-alt1
- new version

* Thu Jan 15 2026 Sergey V Turchin <zerg@altlinux.org> 6.5.5-alt1
- new version

* Wed Dec 10 2025 Sergey V Turchin <zerg@altlinux.org> 6.5.4-alt1
- new version

* Tue Dec 02 2025 Sergey V Turchin <zerg@altlinux.org> 6.5.3-alt2
- fix parse $XDG_CURRENT_DESKTOP

* Tue Nov 18 2025 Sergey V Turchin <zerg@altlinux.org> 6.5.3-alt1
- new version

* Thu Nov 13 2025 Sergey V Turchin <zerg@altlinux.org> 6.5.2-alt1
- new version

* Wed Nov 12 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.6-alt1
- new version

* Mon Oct 06 2025 Dmitrii Fomchenkov <sirius@altlinux.org> 6.4.5-alt2
- added display of the package maintainer when installing from a file
- fixed and improved the package details displayed when installing from a file

* Tue Sep 16 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.5-alt1
- new version

* Fri Aug 22 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.4-alt1
- new version

* Wed Jul 23 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.3-alt3
- make warning smaller

* Wed Jul 23 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.3-alt2
- add warning for third party content

* Tue Jul 15 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.3-alt1
- new version

* Tue Jul 08 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.2-alt1
- new version

* Mon May 26 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.5-alt4
- disable packagekit online updates

* Wed May 14 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.5-alt3
- fix offline updates defaults

* Mon May 12 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.5-alt2
- require kf6-kirigami

* Wed May 07 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.5-alt1
- new version

* Wed Apr 02 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.4-alt1
- new version

* Fri Mar 14 2025 Dmitrii Fomchenkov <sirius@altlinux.org> 6.3.3-alt2
- Update the patch for correcting the markdown syntax of the changelog
  before converting it to HTML.
- Added a notification about a small amount of free disk space before
  updating the system.

* Wed Mar 12 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.3-alt1
- new version

* Wed Mar 05 2025 Dmitrii Fomchenkov <sirius@altlinux.org> 6.3.2-alt3
- remove all empty lines in the changelog

* Thu Feb 27 2025 Dmitrii Fomchenkov <sirius@altlinux.org> 6.3.2-alt2
- improved readability of the package changelog

* Wed Feb 26 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.2-alt1
- new version

* Wed Feb 19 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.1-alt1
- new version

* Fri Feb 14 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.0-alt1
- new version

* Thu Feb 06 2025 Dmitrii Fomchenkov <sirius@altlinux.org> 6.2.5-alt2
- fix the size of markdown document

* Thu Jan 09 2025 Sergey V Turchin <zerg@altlinux.org> 6.2.5-alt1
- new version

* Fri Dec 06 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.4-alt3
- fix russian translation

* Wed Dec 04 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.4-alt2
- remove disttags from apply updates dialog
- highlight removed packages in updates dialog

* Tue Nov 26 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.4-alt1
- new version

* Thu Nov 21 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.3-alt3
- fix package kxmlgui files

* Mon Nov 11 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.3-alt2
- fix showing application page (closes: 51940)

* Wed Nov 06 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.3-alt1
- new version

* Mon Oct 28 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.2-alt1
- new version

* Wed Sep 11 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.5-alt2
- fix russian translation

* Tue Sep 10 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.5-alt1
- new version

* Tue Aug 27 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.4-alt2
- hide reviews preview

* Thu Aug 15 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.4-alt1
- new version

* Thu Jul 11 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.2-alt1
- new version

* Wed Jun 26 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.1-alt1
- new version

* Tue Jun 25 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.0-alt1
- initial build

