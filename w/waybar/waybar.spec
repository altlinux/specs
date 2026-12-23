%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%define _libexecdir %_prefix/libexec
%define helperdir %_libexecdir/%name

Name: waybar
Version: 0.16.0
Release: alt2

Summary: Highly customizable Wayland bar for Sway and Wlroots based compositors
License: MIT
Group: Graphical desktop/Other
URL: https://github.com/Alexays/Waybar.git
VCS: https://github.com/Alexays/Waybar.git

Source: %name-%version.tar
Patch0: 0001-Revert-hyprland-workspaces-range-find-lint-cleanup.patch
Patch1: 0002-Install-missing-man-pages.patch
Patch2: 0003-Fix-backlight-rounding-on-x87.patch
Patch3: waybar-0.16.0-alt-limit-stream-drain.patch

BuildRequires(pre): rpm-build-xdg

BuildRequires: cmake meson
BuildRequires: gcc-c++
BuildRequires: libstdc++-devel-static
BuildRequires: pkgconfig(fmt)
BuildRequires: pkgconfig(gtkmm-3.0)
BuildRequires: pkgconfig(jsoncpp)
BuildRequires: pkgconfig(libevdev)
BuildRequires: pkgconfig(libinput)
BuildRequires: pkgconfig(scdoc)
BuildRequires: pkgconfig(sigc++-2.0)
BuildRequires: pkgconfig(spdlog)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-cursor)
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: pkgconfig(catch2)

# language module
BuildRequires: pkgconfig(xkbregistry)

# sni module
BuildRequires: pkgconfig(dbusmenu-gtk3-0.4)
BuildRequires: pkgconfig(gio-unix-2.0)

# pulseaudio module
BuildRequires: pkgconfig(libpulse)

# backlight
BuildRequires: pkgconfig(libudev)

# network module
BuildRequires: pkgconfig(libnl-3.0)
BuildRequires: pkgconfig(libnl-genl-3.0)

# upower module
BuildRequires: pkgconfig(upower-glib)

# mpd module
BuildRequires: pkgconfig(libmpdclient)

# wireplumber module
BuildRequires: pkgconfig(wireplumber-0.5)
BuildRequires: pkgconfig(libpipewire-0.3)

# jack module
BuildRequires: pkgconfig(jack)

# mpris module
BuildRequires: pkgconfig(playerctl)

BuildRequires: libgtk-layer-shell-devel
BuildRequires: libgps-devel

%description
%summary.

%package gps
Summary: GPS module for Waybar
Group: Graphical desktop/Other
Requires: %name = %version-%release

%description gps
GPS module for Waybar.

%prep
%setup
%autopatch -p1

%build
%meson \
	-Dcpp_std=c++20 \
	-Drfkill=enabled \
	-Dsystemd=enabled
%meson_build

%install
%meson_install

%check
%meson_test

%files
%_bindir/%name
%dir %_xdgconfigdir/%name
%config(noreplace) %_xdgconfigdir/%name/config.jsonc
%config(noreplace) %_xdgconfigdir/%name/style.css
%_userunitdir/%name.service
%exclude %_man5dir/waybar-gps.5.*
%_man5dir/*

%files gps
%dir %_libdir/waybar
%_libdir/waybar/waybar-gps.so
%_man5dir/waybar-gps.5.*

%changelog
* Wed Dec 23 2026 Anton Farygin <rider@altlinux.org> 0.16.0-alt2
- Fixed main loop starvation on continuous command output that caused i586 test timeout.

* Fri Nov 06 2026 Anton Zhukharev <ancieg@altlinux.org> 0.16.0-alt1
- Updated to 0.16.0.

* Fri Jul 24 2026 Anton Zhukharev <ancieg@altlinux.org> 0.15.0-alt1
- Updated to 0.15.0 (ALT#59924).

* Tue Dec 16 2025 Anton Zhukharev <ancieg@altlinux.org> 0.14.0-alt2
- Remove sndio module (ALT#57240).

* Mon Dec 15 2025 Anton Zhukharev <ancieg@altlinux.org> 0.14.0-alt1
- New version (0.14.0)
- Ship systemd user unit (ALT#54456)
- Really build wireplumber module (ALT#57230)

* Wed Mar 26 2025 Artyom Bystrov <arbars@altlinux.org> 0.12.0-alt1
- New version (0.12.0)

* Sun Oct 20 2024 Nazarov Denis <nenderus@altlinux.org> 0.11.0-alt1
- New version (0.11.0)

* Thu Jun 27 2024 Artyom Bystrov <arbars@altlinux.org> 0.10.3-alt1
- New version (0.10.3)

* Wed Dec 20 2023 Alexey Gladkov <legion@altlinux.ru> 0.9.24-alt1
- New version (0.9.24).

* Wed Aug 16 2023 Alexey Gladkov <legion@altlinux.ru> 0.9.22.5.g0a28b50a-alt1
- New git snapshot.
- Enable wireplumber module.

* Tue Jul 18 2023 Alexey Gladkov <legion@altlinux.ru> 0.9.20-alt1
- New version (0.9.20).

* Thu Jul 06 2023 Alexey Gladkov <legion@altlinux.ru> 0.9.19-alt1
- New version (0.9.19).

* Sun Jun 11 2023 Alexey Gladkov <legion@altlinux.ru> 0.9.18-alt1
- New version (0.9.18).

* Thu Jan 12 2023 Alexey Gladkov <legion@altlinux.ru> 0.9.17-alt1
- New version (0.9.17).

* Thu Nov 24 2022 Alexey Gladkov <legion@altlinux.ru> 0.9.16-alt1
- New version (0.9.16).

* Tue Nov 08 2022 Alexey Gladkov <legion@altlinux.ru> 0.9.15-alt1
- New version (0.9.15).

* Fri Jul 22 2022 Alexey Gladkov <legion@altlinux.ru> 0.9.13.41.g0f95db0-alt1
- New snapshot.

* Mon May 23 2022 Alexey Gladkov <legion@altlinux.ru> 0.9.13-alt1
- New version (0.9.13).

* Thu Mar 10 2022 Alexey Gladkov <legion@altlinux.ru> 0.9.12-alt1
- New version (0.9.12).

* Sat Jan 15 2022 Alexey Gladkov <legion@altlinux.ru> 0.9.9-alt1
- New version (0.9.9).

* Tue Oct 05 2021 Alexey Gladkov <legion@altlinux.ru> 0.9.8-alt1
- New version (0.9.8).

* Sat May 08 2021 Alexey Gladkov <legion@altlinux.ru> 0.9.7-alt2
- Add rpm-build-python3 BR.

* Tue Apr 27 2021 Alexey Gladkov <legion@altlinux.ru> 0.9.7-alt1
- New version (0.9.7)
- Update buildrequires.

* Fri Jan 08 2021 Alexey Gladkov <legion@altlinux.ru> 0.9.5-alt1
- New version (0.9.5)
- Replace clock module by custom version.

* Sat Dec 28 2019 Alexey Gladkov <legion@altlinux.ru> 0.9.0-alt1
- New version (0.9.0)
- Add xkb-layout module

* Thu Aug 08 2019 Alexey Gladkov <legion@altlinux.ru> 0.7.2-alt1
- New version (0.7.2)

* Wed May 22 2019 Alexey Gladkov <legion@altlinux.ru> 0.6.6-alt1
- 0.6.6

* Sat May 18 2019 Alexey Gladkov <legion@altlinux.ru> 0.6.5-alt1
- 0.6.5

* Tue Apr 02 2019 Alexey Gladkov <legion@altlinux.ru> 0.5.0-alt1
- 0.5.0

* Thu Jan 03 2019 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.2.3-alt1
- Initial build.
