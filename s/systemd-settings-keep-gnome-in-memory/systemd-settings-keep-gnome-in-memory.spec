Name: systemd-settings-keep-gnome-in-memory
Version: 0.1
Release: alt1

Summary: Systemd config for keeping GNOME Shell and audio in RAM
License: GPL-3.0-or-later
Group: System/Configuration/Boot and Init

Url: https://altlinux.space/
Vcs: https://altlinux.space/BaseALT-GNOME-Team/systemd-settings-keep-gnome-in-memory
Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-macros-systemd
BuildRequires: meson

Requires: systemd

%description
Prevents GNOME Shell, PipeWire, PipeWire-Pulse and WirePlumber memory
from being swapped out. The first 1 GiB of GNOME Shell memory also gets
soft protection from reclaim under memory pressure. Removing the package
restores the default behaviour after the next login.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install

%files
%_userunitdir/org.gnome.Shell@user.service.d/keep-gnome-in-memory.conf
%_userunitdir/pipewire.service.d/keep-pipewire-in-memory.conf
%_userunitdir/pipewire-pulse.service.d/keep-pipewire-pulse-in-memory.conf
%_userunitdir/wireplumber.service.d/keep-wireplumber-in-memory.conf

%changelog
* Tue Dec 08 2026 Pavel Mitrofanov <cobalt@altlinux.org> 0.1-alt1
- Initial build.
