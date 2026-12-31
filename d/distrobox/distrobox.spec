Name: distrobox
Version: 2.0.0
Release: alt1

Summary: Another tool for containerized command line environments on Linux
License: GPL-3.0
Group: System/Configuration/Other

Url: https://github.com/89luca89/distrobox
# Source-url: https://github.com/89luca89/distrobox/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Patch: distrobox-2.0.0-upstream-2331.patch

BuildRequires: golang
BuildRequires: dash

%add_findreq_skiplist %_bindir/%name-init

%description
Use any linux distribution inside your terminal. Distrobox uses podman
or docker to create containers using the linux distribution of your
choice. Created container will be tightly integrated with the host,
allowing to share the HOME directory of the user, external storage,
external usb devices and graphical apps (X11/Wayland) and audio.

%prep
%setup -a1
%patch -p1

%build
%make_build VERSION=%version

%install
%makeinstall_std -o build BINDIR=%_bindir MANDIR=%_man1dir \
    BASHCOMPDIR=%_datadir/bash-completion/completions \
    ZSHCOMPDIR=%_datadir/zsh/site-functions ICONDIR=%_iconsdir/hicolor

%check
%make_build test

%files
%doc docs/*.md
%doc COPYING.md
%_man1dir/%{name}*
%_bindir/%name
%_bindir/%name-create
%_bindir/%name-enter
%_bindir/%name-export
%_bindir/%name-init
%_bindir/%name-list
%_bindir/%name-ls
%_bindir/%name-rm
%_bindir/%name-stop
%_bindir/%name-host-exec
%_bindir/%name-ephemeral
%_bindir/%name-generate-entry
%_bindir/%name-upgrade
%_bindir/%name-assemble
%_iconsdir/hicolor/*/apps/terminal-distrobox-icon.png
%_iconsdir/hicolor/scalable/apps/terminal-distrobox-icon.svg
%_datadir/bash-completion/completions/%{name}*
%_datadir/zsh/site-functions/_%{name}*

%changelog
* Wed Dec 30 2026 Boris Yumankulov <boria138@altlinux.org> 2.0.0-alt1
- new version 2.0.0

* Wed Apr 29 2026 Boris Yumankulov <boria138@altlinux.org> 1.8.2.5-alt1
- new version 1.8.2.5

* Sun Feb 08 2026 Boris Yumankulov <boria138@altlinux.org> 1.8.2.4-alt1
- new version 1.8.2.4

* Fri Jan 23 2026 Boris Yumankulov <boria138@altlinux.org> 1.8.2.3-alt1
- new version 1.8.2.3

* Sat Nov 29 2025 Boris Yumankulov <boria138@altlinux.org> 1.8.2.2-alt1
- new version 1.8.2.2

* Fri Nov 07 2025 Boris Yumankulov <boria138@altlinux.org> 1.8.2.1-alt1
- new version 1.8.2.1

* Wed Feb 05 2025 Boris Yumankulov <boria138@altlinux.org> 1.8.1.2-alt1
- new version 1.8.1.2
- add patch for ALT Linux containers support (ALT bug: 52932)

* Sun Oct 13 2024 Boris Yumankulov <boria138@altlinux.org> 1.8.0-alt1
- new version 1.8.0

* Sun May 19 2024 Boris Yumankulov <boria138@altlinux.org> 1.7.2.1-alt1
- Initial build for Sisyphus (ALT bug: 49431)

