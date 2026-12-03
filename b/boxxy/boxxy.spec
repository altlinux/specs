Name: boxxy
Version: 0.0.35
Release: alt1

Summary: GTK terminal emulator with integrated AI assistants

License: MIT
Group: Terminals
URL: https://github.com/boxxy-dev/boxxy
# Source-url: https://github.com/boxxy-dev/boxxy/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: config.toml
Patch: boxxy-fix-close-active-tab.patch

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust /proc
BuildRequires: pkgconfig(gtk4) >= 4.24
BuildRequires: pkgconfig(libadwaita-1) >= 1.9
BuildRequires: pkgconfig(gtksourceview-5)
BuildRequires: pkgconfig(gstreamer-1.0) pkgconfig(gstreamer-base-1.0)
BuildRequires: pkgconfig(openssl) pkgconfig(sqlite3)
BuildRequires: /usr/bin/desktop-file-validate

%description
Boxxy Terminal is a GTK4 and libadwaita terminal emulator with tabs,
split panes and an integrated AI assistant. Its companion session daemon
keeps terminal sessions running when the application window is closed.

%prep
%setup -a1
%patch -p1
install -vD %SOURCE2 .cargo/config.toml

%build
%rust_build -p boxxy-app -p boxxy-agent --features boxxy-app/disable-self-update

%install
%rust_install boxxy-terminal boxxy-agent
install -Dm644 flatpak/dev.boxxy.BoxxyTerminal.desktop \
    %buildroot%_desktopdir/dev.boxxy.BoxxyTerminal.desktop
install -Dm644 resources/icons/dev.boxxy.BoxxyTerminal.png \
    %buildroot%_datadir/pixmaps/dev.boxxy.BoxxyTerminal.png

%check
desktop-file-validate %buildroot%_desktopdir/dev.boxxy.BoxxyTerminal.desktop

%files
%_bindir/boxxy-terminal
%_bindir/boxxy-agent
%_desktopdir/dev.boxxy.BoxxyTerminal.desktop
%_datadir/pixmaps/dev.boxxy.BoxxyTerminal.png
%doc README.md

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 0.0.35-alt1
- initial build for ALT Sisyphus

