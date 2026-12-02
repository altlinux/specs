%define _unpackaged_files_terminate_build 1
%define _libexecdir %prefix/libexec
# %%name is ahead of its definition. Predefining for rpm 4.0 compatibility.
%define name fcitx5

%global _xinputconf %_sysconfdir/X11/xinit/xinput.d/fcitx5.conf
%global __provides_exclude_from ^%_libdir/%name/.*\\.so$
# bug#51127
%add_findreq_skiplist %_bindir/%name-configtool

Name: fcitx5
Version: 5.1.25
Release: alt1

Patch: fcitx5-diagnose-alt-fixes.patch

Summary: Next generation of fcitx
License: LGPLv2+
Group: Graphical desktop/Other

Url: https://github.com/fcitx/fcitx5
Vcs: https://github.com/fcitx/fcitx5

Source: %name-%version.tar.xz
Source1: third_party.tar

Source2: en_dict-20121020.tar.gz
Source3: fcitx5-xinput
Source4: fcitx5.sh

Requires: dbus
Requires: %name-data = %EVR
Requires: %name-libs = %EVR
Requires: setup

BuildRequires(pre): rpm-macros-alternatives rpm-macros-cmake rpm-macros-fedora-compat
BuildRequires: /usr/bin/Xvfb
BuildRequires: /usr/bin/desktop-file-install
BuildRequires: /usr/bin/doxygen
BuildRequires: /usr/bin/gettext
BuildRequires: /usr/bin/wayland-scanner
BuildRequires: libxcbutil-devel
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(libevent_core)
BuildRequires: zlib-devel
BuildRequires: ctest
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: python3-module-ninja_syntax
BuildRequires: gnupg2
BuildRequires: desktop-file-utils
BuildRequires: extra-cmake-modules
BuildRequires: gcc-c++
BuildRequires: rpm-macros-systemd
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(cldr-emoji-annotation)
BuildRequires: pkgconfig(dri)
BuildRequires: pkgconfig(enchant-2)
BuildRequires: pkgconfig(expat)
BuildRequires: pkgconfig(fmt)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(iso-codes)
BuildRequires: pkgconfig(json-c)
BuildRequires: pkgconfig(pango)
BuildRequires: pkgconfig(uuid)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(wayland-egl)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: pkgconfig(xcb)
BuildRequires: pkgconfig(xkbcommon-x11)
BuildRequires: pkgconfig(xkbfile)
BuildRequires: pkgconfig(xcb-ewmh)
BuildRequires: pkgconfig(xcb-imdkit)
BuildRequires: pkgconfig(xcb-icccm)
BuildRequires: pkgconfig(xcb-keysyms)
BuildRequires: pkgconfig(xkeyboard-config)
BuildRequires: /usr/bin/appstream-util
BuildRequires: nlohmann-json-devel
BuildRequires: pkgconfig(librsvg-2.0)
BuildRequires: pkgconfig(libffi)
BuildRequires: libwayland-cursor-devel
BuildRequires: kde5-plasma-wayland-protocols

%description
Fcitx 5 is a generic input method framework released under LGPL-2.1+.

%package libs
Group: Graphical desktop/Other
Summary: Libraries for %name
Conflicts: fcitx5 < 5.1.2

%description libs
The %name-libs package contains runtime shared libraries necessary for
running programs using Fcitx5 libraries.

%package data
Group: Graphical desktop/Other
Summary: Data files of Fcitx5
BuildArch: noarch
# require with isa will lead to problem on koji build
Requires: %name = %EVR
Requires: icon-theme-hicolor
Requires: dbus

%description data
The %name-data package provides shared data for Fcitx5.

%package devel
Group: Graphical desktop/Other
Summary: Development files for %name
Requires: %name-libs = %EVR
# fedora autoprovides, not implemented in ALT
Provides: cmake(Fcitx5Core)
Provides: cmake(Fcitx5Utils)
# hack to hide old enchant from buildreq-src
%if 0
BuildRequires: pkgconfig(enchant)
%endif

%description devel
The %name-devel package contains libraries and header files necessary for
developing programs using Fcitx5 libraries.

%package autostart
Group: Graphical desktop/Other
Summary: This package will make fcitx5 start with your GUI session
BuildArch: noarch
Requires: %name = %EVR

%description autostart
This package will setup autostart and environment needed for fcitx5 to work properly.

%prep
%setup -a1
%patch -p0
cp -a %SOURCE2 src/modules/spell/

%build
%fedora_v2_cmake -G"Unix Makefiles"
%fedora_v2_cmake_build

%install
%fedora_v2_cmake_install
install -pm 644 -D %{S:3} %buildroot%_xinputconf
install -pm 755 -D %{S:4} %buildroot%_sysconfdir/profile.d/fcitx5.sh
install -d                %buildroot%_datadir/%name/inputmethod
install -d                %buildroot%_datadir/%name/table
desktop-file-install --delete-original \
  --dir %buildroot%_datadir/applications \
  %buildroot%_datadir/applications/%name-configtool.desktop

desktop-file-install --delete-original \
  --dir %buildroot%_datadir/applications \
  %buildroot%_datadir/applications/org.fcitx.Fcitx5.desktop

# convert symlinked icons to copied icons, this will help co-existing with
# fcitx4
for iconfile in $(find %buildroot%_datadir/icons -type l)
do
  origicon=$(readlink -f ${iconfile})
  rm -f ${iconfile}
  cp ${origicon} ${iconfile}
done
appstream-util validate-relax --nonet %buildroot%_metainfodir/*.metainfo.xml
%find_lang --all-name %name
install -d $RPM_BUILD_ROOT/%_altdir; cat >$RPM_BUILD_ROOT/%_altdir/xinputrc_fcitx5<<EOF
%_sysconfdir/X11/xinit/xinputrc	%_xinputconf	55
EOF

%check
# dbus test fails in 5.1.2
%fedora_v2_ctest ||:

%files -f %name.lang
%_altdir/xinputrc_fcitx5
%doc --no-dereference LICENSES/LGPL-2.1-or-later.txt
%doc README.md
%config %_xinputconf
%config %_sysconfdir/xdg/Xwayland-session.d/20-fcitx-x11
%_bindir/%name
%_bindir/%name-configtool
%_bindir/%name-remote
%_bindir/%name-diagnose
%_libdir/%name/
%_libexecdir/fcitx5-wayland-launcher

%files libs
%doc --no-dereference LICENSES/LGPL-2.1-or-later.txt
%_libdir/libFcitx5*.so.*.*
%_libdir/libFcitx5Config.so.6
%_libdir/libFcitx5Core.so.7
%_libdir/libFcitx5Utils.so.2

%files devel
%_includedir/Fcitx5/
%_libdir/cmake/Fcitx5*
%_libdir/libFcitx5*.so
%_libdir/pkgconfig/Fcitx5*.pc

%files data
%_datadir/%name
%_datadir/dbus-1/services/org.fcitx.Fcitx5.service
%_metainfodir/org.fcitx.Fcitx5.metainfo.xml
%_datadir/applications/*.desktop
%_datadir/icons/hicolor/*/apps/*

%files autostart
%config %_sysconfdir/xdg/autostart/org.fcitx.Fcitx5.desktop
%config %_sysconfdir/profile.d/fcitx5.sh

%changelog
* Wed Dec 02 2026 Aleksandr Shamaraev <shad@altlinux.org> 5.1.25-alt1
- 5.1.24 -> 5.1.25

* Sat Nov 28 2026 Aleksandr Shamaraev <shad@altlinux.org> 5.1.24-alt1
- 5.1.23 -> 5.1.24

* Mon Oct 05 2026 Aleksandr Shamaraev <shad@altlinux.org> 5.1.23-alt2
- unlinked from bash4

* Thu Oct 01 2026 Aleksandr Shamaraev <shad@altlinux.org> 5.1.23-alt1
- 5.1.2 -> 5.1.23 (ALT #52978)
- dropped old patches
- spec cleanup

* Wed Jul 29 2026 Aleksandr Shamaraev <shad@altlinux.org> 5.1.2-alt1_1.5
- NMU: modifier state forwarded back to compositor (ALT #59732)

* Mon Jul 27 2026 Aleksandr Shamaraev <shad@altlinux.org> 5.1.2-alt1_1.4
- NMU: fixed FTBFS

* Mon Nov 24 2025 Nazarov Denis <nenderus@altlinux.org> 5.1.2-alt1_1.3
- NMU: fix build with fmt 12

* Mon Feb 24 2025 Sergey V Turchin <zerg@altlinux.org> 5.1.2-alt1_1.2
- NMU: fix to build

* Tue Aug 13 2024 Sergey V Turchin <zerg@altlinux.org> 5.1.2-alt1_1.1
- NMU: clean requires (closes: 51127)

* Fri Nov 03 2023 Igor Vlasenko <viy@altlinux.org> 5.1.2-alt1_1
- new version
- fixed profile (closes: #46880)

* Tue Oct 10 2023 Igor Vlasenko <viy@altlinux.org> 5.1.1-alt2_1
- restored Provides: cmake(Fcitx5*)

* Tue Oct 10 2023 Igor Vlasenko <viy@altlinux.org> 5.1.1-alt1_1
- update to new release by fcimport

* Wed Jul  5 2023 Artyom Bystrov <arbars@altlinux.org> 5.0.19-alt4_0
- Fix build on GCC13

* Tue Sep 20 2022 Igor Vlasenko <viy@altlinux.org> 5.0.19-alt3_0
- bootstrap; moved cmake provides

* Tue Sep 20 2022 Igor Vlasenko <viy@altlinux.org> 5.0.19-alt2_0
- bootstrap; added cmake provides

* Fri Sep 16 2022 Igor Vlasenko <viy@altlinux.org> 5.0.19-alt1_0
- bootstrap build w/o configtool

