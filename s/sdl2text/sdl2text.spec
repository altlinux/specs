Summary: SDL2 text reader with gamepad controls
Name: sdl2text
Version: 1.0
Release: alt1
License: GPLv2
Group: Games/Other
Url: https://rocknix.org

# The sources are tracked in this repository, vendored from the ROCKNIX
# package rocknix-distro: packages/apps/sdl2text (revision v1.0). No
# upstream tarballs exist; package.mk only wraps the single .cpp source.
Source0: %name-%version.tar

BuildRequires: gcc-c++
BuildRequires: libSDL2-devel
BuildRequires: libSDL2_ttf-devel

Requires: fonts-ttf-dejavu

%description
Fullscreen plain-text reader for game guides: SDL2 + SDL2_ttf based,
scrolls with a gamepad (d-pad, sticks, shoulder buttons), touch or
keyboard, remembers the scroll position and font size per file, and
refuses to open a second instance. Ships the game-guides-tool helper
that EmulationStation (runemu.sh) calls to publish the guide path for
the current game.

%prep
%setup

%build
%make_build

%install
%makeinstall_std
install -D -m 0755 game-guides-tool %buildroot%_bindir/game-guides-tool

%files
%_bindir/sdl2text
%_bindir/game-guides-tool

%changelog
* Sun Nov 29 2026 Artyom Bystrov <arbars@altlinux.org> 1.0-alt1
- Initial release: vendored from ROCKNIX packages/apps/sdl2text (v1.0)
  with a common-linux Makefile (CXXFLAGS/LDFLAGS, install target).
