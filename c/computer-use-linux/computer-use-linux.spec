%define _unpackaged_files_terminate_build 1

Name: computer-use-linux
Version: 0.7.78
Release: alt1

Summary: Native Linux desktop control for AI agents over MCP, Pi native tools, and CLI
License: MIT
Group: Graphical desktop/Other
Url: https://github.com/agent-sh/computer-use-linux
VCS: https://github.com/agent-sh/computer-use-linux

ExcludeArch: %ix86

Requires: at-spi2-core
Requires: grim
#Requires: xdotool
#Requires: wtype
#Requires: ydotool
#Requires: gnome-screenshot
#Requires: niri
#Requires: swaymsg
#Requires: gnome-shell

# Source-url: https://github.com/agent-sh/%name/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: vendor-%version.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: cargo-vendor-checksum
BuildRequires: rust-cargo

%description
computer-use-linux gives AI agents real, structured control of a local
Linux desktop: semantic AT-SPI accessibility trees, bounded screenshots,
compositor-aware window targeting, Wayland/X11 input synthesis, and
single-round-trip post-action verification across GNOME,
KDE Plasma/KWin, Hyprland, niri, COSMIC, i3, Sway, labwc and other
wlroots compositors, and X11/EWMH, plus a click-through on-screen
activity indicator on GNOME and on Wayland compositors with
wlr-layer-shell.

%prep
%setup -a1
%rust_prep
cargo-vendor-checksum --vendor vendor --all

%build
%rust_build

%install
%rust_install
mkdir -p %buildroot%_datadir/%name/skills/
cp -r skills/%name/* %buildroot%_datadir/%name/skills/

%files
%doc README.md CHANGELOG.md
%_bindir/%name
%_datadir/%name

%changelog
* Wed Dec 30 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 0.7.78-alt1
- new version

* Mon Dec 28 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 0.7.77-alt1
- new version

* Fri Dec 25 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 0.7.76-alt1
- new version

* Mon Dec 21 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 0.7.73-alt1
- initial build for ALT Linux
