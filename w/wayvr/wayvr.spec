%define _unpackaged_files_terminate_build 1

Name:    wayvr
Version: 26.12.0
Release: alt2

Summary: Your way to enjoy VR on Linux
License: GPL-3.0-only
Group:   Games/Other
URL:     https://github.com/wayvr-org/wayvr
VCS:     https://github.com/wayvr-org/wayvr.git

Source:  %name-%version.tar
Source1: %name-development-%version.tar
Patch0:  wayvr-26.7.0-openvr-system.patch
Patch1:  wayvr-26.12.0-openvr2-chaperone.patch

BuildRequires(pre): rpm-macros-systemd
BuildRequires: rpm-build-rust
BuildRequires: cmake gcc-c++
BuildRequires: libssl-devel libalsa-devel pipewire-libs-devel clang-devel git-core
BuildRequires: python3-dev libshaderc-devel libdbus-devel libxkbcommon-devel
BuildRequires: libxcb-devel libX11-devel libXext-devel libXrandr-devel fontconfig-devel
BuildRequires: libxkbcommon-x11-devel openxr-devel libglvnd-devel libdav1d-devel
BuildRequires: libvulkan-devel glslc libopenvr-devel libudev-devel libinput-devel

Requires: libopenxr
Requires: libopenvr2
Requires: libudev1
Requires: libinput
Requires: xwayland-satellite

ExclusiveArch: x86_64

%description
WayVR (previously WlxOverlay-S)

A lightweight OpenXR/OpenVR overlay for Wayland and X11 desktops.

WayVR lets you access your desktop screens while in VR, and even launch apps
directly in VR.

In comparison to similar overlays, WayVR aims to run alongside VR games and
experiences while having as little performance impact as possible. The UI appearance
and rendering techniques are kept as simple and efficient as possible, while still
allowing a high degree of customizability.

%prep
%setup -a1
%patch0 -p1
%patch1 -p1

mkdir -p .cargo
cat > .cargo/config.toml << 'CARGO_EOF'
[source.crates-io]
replace-with = "vendored-sources"

[source."git+https://github.com/Smithay/smithay.git?rev=0d66849533b475c40c0c461ec182d0f939424452"]
git = "https://github.com/Smithay/smithay.git"
rev = "0d66849533b475c40c0c461ec182d0f939424452"
replace-with = "vendored-sources"

[source."git+https://github.com/galister/ovr_overlay_oyasumi?rev=3b7d24cee24aa2b1ad7dffc5d5c8568508049bdd"]
git = "https://github.com/galister/ovr_overlay_oyasumi"
rev = "3b7d24cee24aa2b1ad7dffc5d5c8568508049bdd"
replace-with = "vendored-sources"

[source."git+https://github.com/galister/rxscreen.git?rev=7197e1de6622b65859e6f2060b5750185e0dad2a"]
git = "https://github.com/galister/rxscreen.git"
rev = "7197e1de6622b65859e6f2060b5750185e0dad2a"
replace-with = "vendored-sources"

[source."git+https://github.com/wayvr-org/libmonado-rs.git?rev=6f66b26930c24a8a2fc57ddcd85704784894c750"]
git = "https://github.com/wayvr-org/libmonado-rs.git"
rev = "6f66b26930c24a8a2fc57ddcd85704784894c750"
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
CARGO_EOF

sed -i -e 's/"files":{[^}]*}/"files":{}/' \
	./vendor/*/.cargo-checksum.json

%build
export OPENVR_NO_VENDOR=1
export SHADERC_LIB_DIR=%_libdir

# whisper feature (whisper-rs vulkan) fails to link on this toolchain:
# undefined refs to ggml-vulkan set_rows_*_rte shader symbols.
%rust_build --no-default-features --features openvr,openxr,osc,wayland,x11

%install
install -Dm755 target/release/%name -t %buildroot%_bindir/
install -Dm755 target/release/wayvrctl -t %buildroot%_bindir/

install -Dm644 %name/%name.desktop -t %buildroot%_desktopdir/
install -Dm644 %name/%name-session.desktop -t %buildroot%_desktopdir/
install -Dm644 %name/%name.png -t %buildroot%_iconsdir/hicolor/128x128/apps/
install -Dm644 %name/%name.svg -t %buildroot%_iconsdir/hicolor/scalable/apps/

sed 's|@prefix@|%_prefix|' %name/contrib/%name.service > %name.service
install -Dm644 %name.service %buildroot%_userunitdir/%name.service

%files
%doc LICENSE README.md
%_bindir/%name
%_bindir/wayvrctl
%_desktopdir/%name.desktop
%_desktopdir/%name-session.desktop
%_iconsdir/hicolor/128x128/apps/%name.png
%_iconsdir/hicolor/scalable/apps/%name.svg
%_userunitdir/%name.service

%changelog
* Fri Dec 25 2026 Sergey Palcheh <minergenon@altlinux.org> 26.12.0-alt2
- fixed build with system OpenVR 2.x (chaperone_setup API)

* Mon Dec 14 2026 Sergey Palcheh <minergenon@altlinux.org> 26.12.0-alt1
- new version 26.12.0

* Wed Oct 21 2026 Sergey Palcheh <minergenon@altlinux.org> 26.8.0-alt1
- new version 26.8.0

* Wed Jul 15 2026 Sergey Palcheh <minergenon@altlinux.org> 26.7.1-alt1
- new version 26.7.1

* Tue Jul 07 2026 Sergey Palcheh <minergenon@altlinux.org> 26.7.0-alt1
- new version 26.7.0
- added patch wayvr-26.7.0-openvr-system.patch
- added patch wayvr-26.7.0-openvr-compat.patch

* Sat Jun 13 2026 Sergey Palcheh <minergenon@altlinux.org> 26.2.1-alt1
- initial build for ALT Sisyphus

