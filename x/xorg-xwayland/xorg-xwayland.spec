%define _libexecdir /usr/libexec
%define _deffontdir catalogue:%_sysconfdir/X11/fontpath.d

Name: xorg-xwayland
Version: 26.1.0
Release: alt1
Epoch: 2
License: MIT
Summary: Wayland X server
Group: System/X11
Url: http://xorg.freedesktop.org
Packager: Valery Inozemtsev <shrek@altlinux.ru>

Source: %name-%version.tar
Patch: %name-%version-%release.patch

Requires: xorg-server-common

BuildRequires: meson egl-wayland-devel libEGL-devel libGL-devel libXaw-devel libXdmcp-devel libXfont2-devel libXpm-devel
BuildRequires: libXrender-devel libXres-devel libXtst-devel libXv-devel libaudit-devel libdbus-devel libdmx-devel libdrm-devel libepoxy-devel
BuildRequires: libgbm-devel libpciaccess-devel libpixman-devel libselinux-devel libssl-devel libtirpc-devel libudev-devel libwayland-client-devel
BuildRequires: libxcb-render-util-devel libxcbutil-devel libxcbutil-icccm-devel libxcbutil-image-devel libxcbutil-keysyms-devel libxkbfile-devel
BuildRequires: libxcvt-devel libxshmfence-devel wayland-protocols xorg-xtrans-devel xorg-proto-devel libgcrypt-devel xkbcomp rendercheck
BuildRequires: pkgconfig(libei-1.0) pkgconfig(liboeffis-1.0) pkgconfig(libdecor-0) libsystemd-devel

%description
Xwayland is an X server for running X clients under Wayland

%package devel
Summary: Development package
Group: Development/C

%description devel
The development package provides the developmental files which are
necessary for developing Wayland compositors using Xwayland

%prep
%setup -q
%patch -p1

%build
%meson \
	-Ddefault_font_path=%_deffontdir \
	-Dxkb_output_dir=%_localstatedir/xkb \
	-Dxcsecurity=true \
	-Dglamor=true \
	-Ddri3=true

%meson_build

%install
%meson_install

%files
%_bindir/Xwayland
%_desktopdir/org.freedesktop.Xwayland.desktop
%_man1dir/Xwayland.1*

%files devel
%_datadir/pkgconfig/*.pc

%changelog
* Thu Dec 17 2026 Valery Inozemtsev <shrek@altlinux.ru> 2:26.1.0-alt1
- 26.1.0

* Wed Nov 11 2026 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.15-alt1
- 24.1.15

* Wed Oct 07 2026 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.14-alt1
- 24.1.14

* Sat Aug 01 2026 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.13-alt2
- update build dependensies

* Wed Jul 08 2026 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.13-alt1
- 24.1.13

* Tue Jun 02 2026 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.12-alt1
- 24.1.12

* Tue Apr 28 2026 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.11-alt1
- 24.1.11

* Wed Apr 15 2026 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.10-alt1
- 24.1.10

* Wed Oct 29 2025 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.9-alt1
- 24.1.9

* Fri Jun 20 2025 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.8-alt1
- 24.1.8

* Wed Jun 18 2025 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.7-alt1
- 24.1.7

* Tue Feb 25 2025 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.6-alt1
- 24.1.6

* Tue Feb 11 2025 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.5-alt1
- 24.1.5

* Wed Oct 30 2024 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.4-alt1
- 24.1.4

* Wed Oct 02 2024 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.3-alt1
- 24.1.3

* Wed Aug 07 2024 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.2-alt1
- 24.1.2

* Mon Jul 15 2024 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.1-alt1
- 24.1.1

* Wed May 15 2024 Valery Inozemtsev <shrek@altlinux.ru> 2:24.1.0-alt1
- 24.1.0

* Tue Apr 09 2024 Valery Inozemtsev <shrek@altlinux.ru> 2:23.2.6-alt1
- 23.2.6

* Thu Apr 04 2024 Valery Inozemtsev <shrek@altlinux.ru> 2:23.2.5-alt1
- 23.2.5

* Tue Jan 16 2024 Valery Inozemtsev <shrek@altlinux.ru> 2:23.2.4-alt1
- 23.2.4

* Wed Dec 13 2023 Valery Inozemtsev <shrek@altlinux.ru> 2:23.2.3-alt1
- 23.2.3

* Wed Nov 01 2023 Valery Inozemtsev <shrek@altlinux.ru> 2:23.2.2-alt2
- enabled emulated input support (closes: #48278)

* Wed Oct 25 2023 Valery Inozemtsev <shrek@altlinux.ru> 2:23.2.2-alt1
- 23.2.2

* Wed Sep 20 2023 Valery Inozemtsev <shrek@altlinux.ru> 2:23.2.1-alt1
- 23.2.1

* Wed Aug 16 2023 Valery Inozemtsev <shrek@altlinux.ru> 2:23.2.0-alt1
- 23.2.0

* Fri Jun 09 2023 Valery Inozemtsev <shrek@altlinux.ru> 2:23.1.2-alt1
- 23.1.2

* Wed Mar 29 2023 Valery Inozemtsev <shrek@altlinux.ru> 2:23.1.1-alt1
- 23.1.1

* Thu Mar 23 2023 Valery Inozemtsev <shrek@altlinux.ru> 2:23.1.0-alt1
- 23.1.0

* Tue Feb 07 2023 Valery Inozemtsev <shrek@altlinux.ru> 2:22.1.8-alt1
- 22.1.8

* Fri Jan 20 2023 Valery Inozemtsev <shrek@altlinux.ru> 2:22.1.7-alt2
- glamor: Don't initialize on softpipe (closes: #44985)

* Mon Dec 19 2022 Valery Inozemtsev <shrek@altlinux.ru> 2:22.1.7-alt1
- 22.1.7

* Wed Dec 14 2022 Valery Inozemtsev <shrek@altlinux.ru> 2:22.1.6-alt1
- 22.1.6

* Wed Nov 02 2022 Valery Inozemtsev <shrek@altlinux.ru> 2:22.1.5-alt1
- 22.1.5

* Thu Oct 20 2022 Valery Inozemtsev <shrek@altlinux.ru> 2:22.1.4-alt1
- 22.1.4

* Wed Jul 13 2022 Valery Inozemtsev <shrek@altlinux.ru> 2:22.1.3-alt1
- 22.1.3

* Thu May 26 2022 Valery Inozemtsev <shrek@altlinux.ru> 2:22.1.2-alt1
- 22.1.2

* Thu Mar 31 2022 Valery Inozemtsev <shrek@altlinux.ru> 2:22.1.1-alt1
- 22.1.1

* Thu Feb 17 2022 Valery Inozemtsev <shrek@altlinux.ru> 2:22.1.0-alt1
- 22.1.0

* Fri Jan 21 2022 Valery Inozemtsev <shrek@altlinux.ru> 2:22.0.99.901-alt1
- 22.1.0 RC1

* Tue Dec 14 2021 Valery Inozemtsev <shrek@altlinux.ru> 2:21.1.4-alt1
- 21.1.4

* Tue Nov 09 2021 Valery Inozemtsev <shrek@altlinux.ru> 2:21.1.3-alt1
- 21.1.3

* Fri Jul 09 2021 Valery Inozemtsev <shrek@altlinux.ru> 2:21.1.2-alt1
- 21.1.2

* Wed Apr 14 2021 Valery Inozemtsev <shrek@altlinux.ru> 2:21.1.1-alt1
- 21.1.1

* Fri Mar 19 2021 Valery Inozemtsev <shrek@altlinux.ru> 2:21.1.0-alt1
- initial release

