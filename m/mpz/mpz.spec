%def_without qt5

Name: mpz
Version: 2.1.10
Release: alt1

Summary: Music player for the large local collections

License: GPL-3.0-or-later
Group: Sound
Url: https://github.com/olegantonyan/mpz

Packager: Vitaly Lipatov <lav@altlinux.ru>

# Source-url: https://github.com/olegantonyan/mpz/archive/%version.tar.gz
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake
%if_with qt5
BuildRequires: qt5-base-devel qt5-multimedia-devel qt5-x11extras-devel
%else
BuildRequires: pkgconfig(Qt6Core)
BuildRequires: pkgconfig(Qt6Widgets)
BuildRequires: pkgconfig(Qt6Multimedia)
BuildRequires: pkgconfig(Qt6Network)
BuildRequires: pkgconfig(Qt6Concurrent)
BuildRequires: pkgconfig(Qt6DBus)
BuildRequires: pkgconfig(Qt6Svg)
%endif

BuildRequires: pkgconfig(yaml-cpp)
BuildRequires: pkgconfig(taglib)
BuildRequires: pkgconfig(libebur128)
BuildRequires: pkgconfig(libmpdclient)
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(qhotkey) cmake(cpptrace)

%description
Music player for big local collections. Treats your folders with music as a library.
Features 3-column UI: directory tree viewer, playlists list and tracks from current playlist.
Similar to "album list" in Foobar2000.

%prep
%setup
rm -rv 3rdparty/{yaml-cpp,taglib,libebur128,libmpdclient,sqlite-amalgamation,QHotkey,cpptrace}-*

%build
%cmake \
    -DUSE_SYSTEM_YAMLCPP=TRUE \
    -DUSE_SYSTEM_TAGLIB=TRUE \
    -DUSE_SYSTEM_LIBEBUR128=TRUE \
    -DUSE_SYSTEM_LIBMPDCLIENT=TRUE \
    -DUSE_SYSTEM_SQLITE3=TRUE \
    -DUSE_SYSTEM_QHOTKEY=TRUE \
    -DUSE_SYSTEM_CPPTRACE=TRUE \
    %nil
%cmake_build

%install
%cmake_install
rm -v %buildroot/usr/share/licenses/mpz/license.txt

%files
%doc license.txt
%_bindir/%name
%_desktopdir/org.mpz_player.mpz.desktop
%_datadir/metainfo/org.mpz_player.mpz.metainfo.xml
%_iconsdir/hicolor/*x*/apps/org.mpz_player.mpz.png
%_iconsdir/hicolor/scalable/apps/org.mpz_player.mpz.svg

%changelog
* Fri Dec 18 2026 Vitaly Lipatov <lav@altlinux.ru> 2.1.10-alt1
- new version 2.1.10

* Wed Nov 04 2026 Vitaly Lipatov <lav@altlinux.ru> 2.1.9-alt1
- new version 2.1.9

* Mon Oct 19 2026 Vitaly Lipatov <lav@altlinux.ru> 2.1.8-alt1
- new version 2.1.8

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 2.1.7-alt1
- new version 2.1.7
- use upstream reverse-DNS desktop/icon names, pack AppStream metainfo
- build with system libebur128, libmpdclient and sqlite3
- build with system QHotkey and cpptrace

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 2.0.17-alt1
- new version 2.0.17
- add BR: Qt6Svg (new upstream dependency)
- package scalable SVG icon

* Wed Mar 11 2026 Vitaly Lipatov <lav@altlinux.ru> 2.0.3-alt1
- new version 2.0.3

* Wed Mar 12 2025 Vitaly Lipatov <lav@altlinux.ru> 1.1.1-alt1
- new version 1.1.1
- switched to cmake
- switched to Qt6
- use system yaml-cpp, taglib

* Tue Dec 03 2024 Vitaly Lipatov <lav@altlinux.ru> 1.0.26-alt1
- new version 1.0.26 (with rpmrb script)

* Sun Mar 12 2023 Vitaly Lipatov <lav@altlinux.ru> 1.0.23-alt1
- new version 1.0.23 (with rpmrb script)

* Sun Jul 17 2022 Vitaly Lipatov <lav@altlinux.ru> 1.0.20-alt1
- new version 1.0.20 (with rpmrb script)

* Sun Dec 19 2021 Vitaly Lipatov <lav@altlinux.ru> 1.0.19-alt1
- new version 1.0.19 (with rpmrb script)

* Tue Aug 24 2021 Vitaly Lipatov <lav@altlinux.ru> 1.0.15-alt1
- new version 1.0.15 (with rpmrb script)

* Mon Aug 16 2021 Vitaly Lipatov <lav@altlinux.ru> 1.0.14-alt1
- new version 1.0.14 (with rpmrb script)

* Mon Dec 14 2020 Vitaly Lipatov <lav@altlinux.ru> 1.0.11-alt1
- new version 1.0.11 (with rpmrb script)

* Sat Oct 31 2020 Vitaly Lipatov <lav@altlinux.ru> 1.0.8-alt1
- new version 1.0.8 (with rpmrb script)

* Sat Oct 24 2020 Vitaly Lipatov <lav@altlinux.ru> 1.0.7-alt1
- new version 1.0.7 (with rpmrb script)

* Tue Oct 20 2020 Vitaly Lipatov <lav@altlinux.ru> 1.0.5-alt1
- new version 1.0.5 (with rpmrb script)

* Fri Oct 16 2020 Vitaly Lipatov <lav@altlinux.ru> 1.0.3-alt1
- new version 1.0.3 (with rpmrb script)

* Mon Oct 12 2020 Vitaly Lipatov <lav@altlinux.ru> 1.0.2-alt1
- new version 1.0.2 (with rpmrb script)

* Sat Oct 10 2020 Vitaly Lipatov <lav@altlinux.ru> 1.0.1-alt1
- initial build for ALT Sisyphus

* Sun Aug 9 2020 Oleg Antonyan <oleg.b.antonyan@gmail.com>
- First public release
