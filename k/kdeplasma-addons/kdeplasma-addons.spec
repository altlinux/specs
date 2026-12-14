%define rname kdeplasma-addons

%ifarch %not_qt6_qtwebengine_arches
%def_disable qtwebengine
%else
%def_enable qtwebengine
%endif
%def_enable kameleon

%define sover 6
%define libplasmacomicprovidercore libplasmacomicprovidercore%sover
%define libplasmapotdprovidercore libplasmapotdprovidercore%sover
%define libplasmaweatherprivate libplasmaweatherprivate%sover
%define libplasmaweatherdata libplasmaweatherdata%sover
%define libplasmaweatherion libplasmaweatherion%sover

Name: %rname
Version: 6.7.6
Release: alt5
#Epoch: 1
%K6init

Group: Graphical desktop/KDE
Summary: KDE Frameworks 6 Plasma addons
Url: http://www.kde.org
License: GPL-2.0-or-later

Requires: %name-common = %version-%release
# desktop cube
Requires: qt6-quick3d
# plasma.quickshare
Requires: kf6-purpose
# plasma.diskquota
Requires: quota
#
Requires: libkf6itemmodels kf6-purpose kf6-kirigami-addons
#
Provides: plasma5-addons = 1:%version-%release
Obsoletes: plasma5-addons < 1:%version-%release

Source: %rname-%version.tar
Source1: vendor.tar

Patch1: alt-sover.patch
Patch2: alt-def-dict.patch
Patch3: alt-displayname-filter.patch
Patch4: alt-del-ions.patch
Patch5: alt-qmk-via-api-hidraw.patch
Patch6: alt-word-filter.patch
# FC
Patch100: kdeplasma-addons-6.7.0-qmk-via-api-0.8.patch

BuildRequires(pre): rpm-build-kf6 rpm-macros-qt6-webengine
BuildRequires: extra-cmake-modules gcc-c++ qt6-declarative-devel  qt6-declarative-devel qt6-svg-devel qt6-5compat-devel
%if_enabled qtwebengine
BuildRequires: qt6-webengine-devel
%endif
BuildRequires: libxcbutil-image-devel libxcb-devel
BuildRequires: libvulkan-devel
BuildRequires: libudev-devel libhidapi-devel
%if_enabled kameleon
BuildRequires: /usr/bin/rustc rust-cargo corrosion
%endif
BuildRequires: kf6-karchive-devel kf6-kauth-devel kf6-kbookmarks-devel kf6-kcmutils-devel kf6-kcodecs-devel kf6-kcompletion-devel
BuildRequires: kf6-kconfig-devel kf6-kconfigwidgets-devel kf6-kcoreaddons-devel kf6-kcrash-devel kf6-kdbusaddons-devel
BuildRequires: kf6-kdoctools kf6-kdoctools-devel
BuildRequires: kf6-kglobalaccel-devel kf6-kguiaddons-devel kf6-ki18n-devel kf6-kirigami-devel
BuildRequires: kf6-kiconthemes-devel  kf6-kio-devel kf6-kitemmodels-devel kf6-kitemviews-devel kf6-kjobwidgets-devel
BuildRequires: kf6-knotifications-devel kf6-kpackage-devel kf6-kparts-devel kf6-krunner-devel kf6-kservice-devel kf6-ktextwidgets-devel
BuildRequires: kf6-kunitconversion-devel kf6-kwidgetsaddons-devel kf6-kwindowsystem-devel kf6-kxmlgui-devel 
BuildRequires: kf6-solid-devel kf6-sonnet-devel kf6-knewstuff-devel kf6-ksvg-devel
BuildRequires: kf6-kdeclarative-devel kf6-kholidays-devel kf6-networkmanager-qt-devel
BuildRequires: plasma6-lib-devel plasma6-activities-devel plasma6-plasma5support-devel
BuildRequires: plasma-workspace-devel plasma6-libksysguard-devel

%description
Plasma addons.

%package common
Summary: %name common package
Group: System/Configuration/Other
Requires: kde-common
Provides: plasma5-addons-common = 1:%version-%release
Obsoletes: plasma5-addons-common < 1:%version-%release
%description common
%name common package

%package devel
Group: Development/KDE and QT
Summary: Development files for %name
Requires: %name-common >= %EVR
Conflicts: plasma5-addons-devel < 1:%version-%release
%description devel
The %name-devel package contains libraries and header files for
developing applications that use %name.

%package -n %libplasmacomicprovidercore
Group: System/Libraries
Summary: %name library
Requires: %name-common >= %EVR
%description -n %libplasmacomicprovidercore
%name library.

%package -n %libplasmaweatherprivate
Group: System/Libraries
Summary: %name library
Requires: %name-common >= %EVR
%description -n %libplasmaweatherprivate
%name library.

%name library.
%package -n %libplasmaweatherion
Group: System/Libraries
Summary: %name library
Requires: %name-common >= %EVR
%description -n %libplasmaweatherion
%name library.

%package -n %libplasmaweatherdata
Group: System/Libraries
Summary: %name library
Requires: %name-common >= %EVR
%description -n %libplasmaweatherdata
%name library.

%package -n %libplasmapotdprovidercore
Group: System/Libraries
Summary: %name library
Requires: %name-common >= %EVR
%description -n %libplasmapotdprovidercore
%name library.

%prep
%setup -n %rname-%version -a1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
#
%patch100 -p1

sed -i "s|@PROJECT_VERSION@|%version|" wallpapers/potd/plugins/CMakeLists.txt
sed -i "s|@PROJECT_VERSION_MAJOR@|%sover|" wallpapers/potd/plugins/CMakeLists.txt

# exclude components
sed -i '/^add_subdirectory(comic)/d' applets/CMakeLists.txt
%if_disabled kameleon
sed -i '/^add_subdirectory(kameleon)/d' kdeds/CMakeLists.txt
sed -i '/find_package.*Corrosion/d' CMakeLists.txt
%endif

# disable krunners by default
for d in runners/*/*.json ; do
    sed -i '/EnabledByDefault/s|true|false|' $d
done

# disable applets by default
for a in weather; do
    sed -i '/EnabledByDefault/s|true|false|' $d applets/$a/metadata.json
done

%build
%K6build \
    -DKDE_INSTALL_INCLUDEDIR=%_K6inc \
    #

%install
%K6install
%K6install_move data kwin kdevappwizard kdevfiletemplates locale knsrcfiles
%K6install_move icon all
%find_lang %name --all-name
# ensure arch-dependence
touch touch-%_arch

%files common -f %name.lang
%doc touch-%_arch LICENSES/*
%_K6icon/*/*/*/*.*
%_datadir/qlogging-categories6/*.*categories

%files
%_K6plug/kf6/krunner/kcms/*.so
%_K6plug/plasma/applets/*.so
%_K6plug/plasmacalendarplugins/*
%_K6plug/potd/
%_K6plug/kf6/krunner/*.so
%_K6plug/kwin/effects/configs/*.so
%dir %_K6plug/plasma/weather_ions/
%_K6plug/plasma/weather_ions/*.so
%_K6qml/org/kde/plasma/private/*/
%_K6qml/org/kde/plasmacalendar/*/
%_K6qml/org/kde/plasma/wallpapers/potd/
%_K6data/plasma/*
%_K6data/kwin/*
%_K6notif/*
%_datadir/metainfo/*.xml
%if_enabled kameleon
%_K6exec/*kameleon*
%_K6exec/kauth/*kameleon*
%_K6plug/kf6/kded/*kameleon*.so
%_K6dbus_sys_srv/*kameleon*.service
%_K6dbus/system.d/*kameleon*.conf
%_datadir/polkit-1/actions/*kameleon*.policy
%endif

# comic
#%_K6data/knsrcfiles/*.knsrc
#%_K6plug/kpackage/packagestructure/*.so
#%_K6srvtyp/*

%files devel
%_K6inc/plasma/potdprovider/
%_K6inc/plasma/weather/
%_K6link/lib*.so
%_libdir/cmake/PlasmaPotdProvider/
%_libdir/cmake/PlasmaWeather/
%_K6data/kdev*/templates/*.tar.*

#%files -n %libplasmacomicprovidercore
#%_K6lib/libplasmacomicprovidercore.so.*
#%_K6lib/libplasmacomicprovidercore.so.%sover
%files -n %libplasmaweatherdata
%_K6lib/libplasmaweatherdata.so.*
%_K6lib/libplasmaweatherdata.so.%sover
%files -n %libplasmaweatherion
%_K6lib/libplasmaweatherion.so.*
%_K6lib/libplasmaweatherion.so.%sover
%files -n %libplasmapotdprovidercore
%_K6lib/libplasmapotdprovidercore.so.*
%_K6lib/libplasmapotdprovidercore.so.%sover


%changelog
* Mon Dec 14 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.6-alt5
- update dict word filter

* Thu Dec 10 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.6-alt4
- update dict word filter

* Thu Nov 19 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.6-alt3
- update dict word filter

* Thu Nov 19 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.6-alt2
- update dict word filter

* Thu Nov 05 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.6-alt1
- new version

* Tue Oct 13 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.5-alt2
- update word-filter.patch

* Fri Sep 11 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.5-alt1
- new version

* Fri Aug 28 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.4-alt2
- add unwanted words filter for online dictionaries

* Tue Aug 04 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.4-alt1
- new version

* Mon Jul 20 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.3-alt2
- return kameleon

* Wed Jul 15 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.3-alt1
- new version

* Wed Jul 01 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.2-alt1
- new version

* Mon Jun 29 2026 Sergey V Turchin <zerg@altlinux.org> 6.7.1-alt1
- new version

* Tue May 12 2026 Sergey V Turchin <zerg@altlinux.org> 6.6.5-alt1
- new version

* Thu Apr 09 2026 Sergey V Turchin <zerg@altlinux.org> 6.6.4-alt1
- new version

* Mon Mar 30 2026 Sergey V Turchin <zerg@altlinux.org> 6.6.3-alt1
- new version

* Wed Mar 11 2026 Sergey V Turchin <zerg@altlinux.org> 6.5.6-alt1
- new version

* Mon Mar 02 2026 Sergey V Turchin <zerg@altlinux.org> 6.5.5-alt4
- remove weather ions with poor connection

* Thu Feb 26 2026 Ajrat Makhmutov <rauty@altlinux.org> 6.5.5-alt3
- add displayname filter

* Thu Feb 19 2026 Sergey V Turchin <zerg@altlinux.org> 6.5.5-alt2
- disable weather applet by default

* Thu Jan 15 2026 Sergey V Turchin <zerg@altlinux.org> 6.5.5-alt1
- new version

* Wed Dec 10 2025 Sergey V Turchin <zerg@altlinux.org> 6.5.4-alt1
- new version

* Tue Nov 18 2025 Sergey V Turchin <zerg@altlinux.org> 6.5.3-alt1
- new version

* Thu Nov 13 2025 Sergey V Turchin <zerg@altlinux.org> 6.5.2-alt1
- new version

* Wed Nov 12 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.6-alt1
- new version

* Tue Sep 16 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.5-alt1
- new version

* Fri Aug 22 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.4-alt1
- new version

* Tue Jul 15 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.3-alt1
- new version

* Tue Jul 08 2025 Sergey V Turchin <zerg@altlinux.org> 6.4.2-alt1
- new version

* Wed May 07 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.5-alt1
- new version

* Wed Apr 02 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.4-alt1
- new version

* Wed Mar 12 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.3-alt1
- new version

* Wed Feb 26 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.2-alt1
- new version

* Wed Feb 19 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.1-alt1
- new version

* Fri Feb 14 2025 Sergey V Turchin <zerg@altlinux.org> 6.3.0-alt1
- new version

* Thu Jan 09 2025 Sergey V Turchin <zerg@altlinux.org> 6.2.5-alt1
- new version

* Tue Nov 26 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.4-alt1
- new version

* Wed Nov 06 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.3-alt1
- new version

* Mon Oct 28 2024 Sergey V Turchin <zerg@altlinux.org> 6.2.2-alt1
- new version

* Tue Sep 10 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.5-alt1
- new version

* Thu Aug 15 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.4-alt1
- new version

* Thu Jul 11 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.2-alt1
- new version

* Wed Jun 26 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.1-alt1
- new version

* Tue Jun 25 2024 Sergey V Turchin <zerg@altlinux.org> 6.1.0-alt1
- initial build

