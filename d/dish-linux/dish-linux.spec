%define _unpackaged_files_terminate_build 1

Name:    dish-linux
Version: 2.9.0
Release: alt1

Summary: Native Linux client for the Satellite wireless-gamepad server
License: LGPL-3.0-or-later
Group:   System/Configuration/Hardware
URL:     https://tinkernorth.github.io/dish-linux/
VCS:     https://github.com/TinkerNorth/dish-linux.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake gcc-c++
BuildRequires: qt6-base-devel qt6-svg-devel qt6-declarative-devel qt6-tools-devel
BuildRequires: libsodium-devel libSDL2-devel libopus-devel librsvg-utils
Requires: icon-theme-hicolor
Requires: libqt6-quickcontrols2basic
Requires: libqt6-quicklayouts
Requires: libqt6-quickeffects
Requires: libqt6-svg
Requires: udev

ExcludeArch: i586

%description
Turns the gamepads attached to a Linux machine into wireless controllers
for another machine on the same network.

Dish is one half of a pair: it does nothing on its own. For full operation
a Satellite server must run on the gaming machine on the same LAN. On Linux
the receiver side is packaged as satellite-dish (install it on the gaming
host, not on the machine with the gamepads); on Windows use the official
SatelliteSetup.exe with the ViGEmBus driver.

%prep
%setup

%build
%cmake \
    -DDISH_BUILD_TESTS=OFF \
    -DDISH_REQUIRE_TRANSLATIONS=ON

%cmake_build

%install
%cmake_install

%post
# Reload udev so the bundled 70-dish-hidraw.rules takes effect, and replay a
# change event so pads already attached pick up the rule this session.
if [ -x /usr/bin/udevadm ]; then
    /usr/bin/udevadm control --reload-rules >/dev/null 2>&1 || :
    /usr/bin/udevadm trigger --subsystem-match=hidraw --action=change >/dev/null 2>&1 || :
fi
:; exit 0

%postun
if [ "$1" = 0 ]; then
    if [ -x /usr/bin/udevadm ]; then
        /usr/bin/udevadm control --reload-rules >/dev/null 2>&1 || :
    fi
fi
:; exit 0

%files
%_bindir/dish
%dir %_datadir/metainfo
%_datadir/metainfo/com.tinkernorth.Dish.metainfo.xml
%_docdir/dish
%_desktopdir/com.tinkernorth.Dish.desktop
%_iconsdir/hicolor/*/apps/com.tinkernorth.Dish.png
%_iconsdir/hicolor/scalable/apps/com.tinkernorth.Dish.svg
%_udevrulesdir/70-dish-hidraw.rules
%_man1dir/dish.1*

%changelog
* Thu Dec 03 2026 Sergey Palcheh <minergenon@altlinux.org> 2.9.0-alt1
- new version 2.9.0

* Tue Nov 24 2026 Sergey Palcheh <minergenon@altlinux.org> 2.8.1-alt1
- new version 2.8.1

* Fri Nov 20 2026 Sergey Palcheh <minergenon@altlinux.org> 2.7.1-alt1
- new version 2.7.1

* Mon Nov 16 2026 Sergey Palcheh <minergenon@altlinux.org> 2.7.0-alt1
- new version 2.7.0

* Tue Nov 03 2026 Sergey Palcheh <minergenon@altlinux.org> 2.6.0-alt1
- new version 2.6.0

* Tue Oct 27 2026 Sergey Palcheh <minergenon@altlinux.org> 2.5.0-alt1
- new version 2.5.0

* Mon Oct 26 2026 Sergey Palcheh <minergenon@altlinux.org> 2.4.0-alt1
- new version 2.4.0

* Wed Oct 21 2026 Sergey Palcheh <minergenon@altlinux.org> 2.3.0-alt1
- new version 2.3.0

* Fri Oct 09 2026 Sergey Palcheh <minergenon@altlinux.org> 2.2.1-alt1
- new version 2.2.1

* Tue Sep 22 2026 Sergey Palcheh <minergenon@altlinux.org> 2.1.0-alt1
- new version 2.1.0

* Fri Sep 18 2026 Sergey Palcheh <minergenon@altlinux.org> 2.0.0-alt1
- Initial build for Sisyphus
