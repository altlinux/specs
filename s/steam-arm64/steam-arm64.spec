Name: steam-arm64
Version: 1.0.1
Release: alt3

Summary: Launcher for the native ARM64 Steam client
License: MIT and ALT-Steam
Group: Games/Other

URL: http://www.steampowered.com/
Packager: Nazarov Denis <nenderus@altlinux.org>

ExclusiveArch: aarch64

# Upstream sources (launcher script, desktop file, man page, license),
# published at https://altlinux.space/nenderus/steam-arm64 (tag v1.0.1).
Source0: %name-%version.tar
# Valve files, taken verbatim from steam-launcher 1.0.0.87
# (repo.steampowered.com/steam/archive/stable/steam_1.0.0.87.tar.gz):
# icons and the subscriber agreement only, no scripts or binaries.
Source1: steam-launcher.tar

# udev rules for game controllers (shared noarch package)
Requires: steam-devices
# launcher / bootstrap
Requires: bash
Requires: bsdtar
Requires: coreutils
Requires: curl
# client needs lsof to establish its IPC connection to steamwebhelper;
# without it startup fails with "Unexpected Transport Error (0x3008)"
Requires: lsof
# client runtime libraries (NEEDED entries of the steamrtarm64 binaries)
Requires: libGL
Requires: libSDL3
Requires: libX11
Requires: libXcomposite
Requires: libXdamage
Requires: libXext
Requires: libXfixes
Requires: libXi
Requires: libXrandr
Requires: libXrender
Requires: libXtst
Requires: glib2
Requires: libgio
Requires: libgdk-pixbuf
Requires: libgtk+2
Requires: libibus
Requires: libpulseaudio
Requires: libva
Requires: pipewire-libs
# games / runtimes
Requires: sysctl-conf-userns
Requires: xorg-xwayland

# apt-get install steam on aarch64 resolves to this package (the i586
# source steam does not build for aarch64)
Provides: steam = %EVR

%description
Launcher for the native ARM64 (aarch64) Steam client. The package contains
no Valve binaries: on the first run the launcher downloads the client from
Valve CDN (the "stable" linuxarm64 client manifest) and runs it; the client
keeps itself up to date afterwards. Set STEAM_CLIENT_BRANCH=publicbeta to
track the public beta branch instead.

Windows games run through Proton with the built-in FEX emulator, and the
Steam Linux Runtime for arm64 is fetched by the client on the first game
launch, so no FEX or Proton host packages are required.

%prep
%setup -a 1

%install
%__install -Dp -m0755 steam-arm64-launcher %buildroot%_bindir/steam
%__install -Dp -m0644 steam-arm64.desktop %buildroot%_desktopdir/steam.desktop
for s in 16 24 32 48 256; do
	%__install -Dp -m0644 steam-launcher/icons/$s/steam.png %buildroot%_iconsdir/hicolor/${s}x${s}/apps/steam.png
done
%__install -Dp -m0644 steam-launcher/icons/48/steam.png %buildroot%_pixmapsdir/steam.png
%__install -Dp -m0644 steam-launcher/icons/48/steam_tray_mono.png %buildroot%_pixmapsdir/steam_tray_mono.png
%__install -Dp -m0644 steam-launcher/steam_subscriber_agreement.txt %buildroot%_defaultdocdir/steam/steam_subscriber_agreement.txt
%__install -Dp -m0644 LICENSE %buildroot%_defaultdocdir/steam/LICENSE
%__install -Dp -m0644 README.md %buildroot%_defaultdocdir/steam/README
%__install -Dp -m0644 steam.6 %buildroot%_man6dir/steam.6

%files
%_bindir/steam
%_desktopdir/steam.desktop
%_iconsdir/hicolor/*/apps/steam.png
%_pixmapsdir/steam.png
%_pixmapsdir/steam_tray_mono.png
%_man6dir/steam*
%dir %_defaultdocdir/steam
%_defaultdocdir/steam/*

%changelog
* Sat Dec 26 2026 Nazarov Denis <nenderus@altlinux.org> 1.0.1-alt3
- Add Provides: steam = %EVR so that "apt-get install steam" resolves
  to this package on aarch64

* Wed Dec 24 2026 Nazarov Denis <nenderus@altlinux.org> 1.0.1-alt2
- Add lsof to Requires: the client needs it to establish the IPC
  connection to steamwebhelper; without lsof startup fails with
  "Unexpected Transport Error (0x3008)"

* Sat Dec 12 2026 Nazarov Denis <nenderus@altlinux.org> 1.0.1-alt1
- Update launcher to upstream v1.0.1: restore client restart handling
  lost in the initial packaging (relaunch by exit code 42 after an update)

* Sat Dec 12 2026 Nazarov Denis <nenderus@altlinux.org> 1.0-alt1
- Initial build: launcher for the native ARM64 Steam client (binary
  package steam-arm64 installs the executable as /usr/bin/steam)
- Launcher sources live upstream at
  https://altlinux.space/nenderus/steam-arm64 (tag v1.0.1)
- The package ships no Valve binaries: the client is downloaded from Valve
  CDN on the first run (stable linuxarm64 manifest by default,
  STEAM_CLIENT_BRANCH=publicbeta switches to the public beta)
