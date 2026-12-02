Name: systemd-settings-hibernation-disable
Version: 0.1
Release: alt1

Summary: Systemd config for disabling hibernation
License: GPL-3.0-or-later
Group: System/Configuration/Boot and Init

Url: https://altlinux.space/
Vcs: https://altlinux.space/BaseALT-GNOME-Team/systemd-settings-hibernation-disable
Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-macros-systemd
BuildRequires: meson

Requires: systemd

%description
Disables hibernation (systemctl hibernate,
suspend-then-hibernate and hybrid-sleep) while leaving suspend
enabled. Removing the package restores the default behaviour.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install

%files
%_systemd_dir/sleep.conf.d/disable-hibernation.conf

%changelog
* Wed Dec 02 2026 Pavel Mitrofanov <cobalt@altlinux.org> 0.1-alt1
- Initial build.
