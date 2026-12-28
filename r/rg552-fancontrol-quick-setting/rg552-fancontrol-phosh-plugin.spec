%define adwaita_ver 1.0.0
Name: rg552-fancontrol-quick-setting
Version: 0.2.0
Release: alt1

Summary: Change the fan mode on the RG552
License: GPL-3.0-or-later
Group: System/Kernel and hardware

Url: https://github.com/Maks1mS/rg552-fancontrol-phosh-plugin
Vcs: https://github.com/Maks1mS/rg552-fancontrol-phosh-plugin
Source: %name-%version.tar

Requires: rg552-hw-control

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson
BuildRequires: pkgconfig(gobject-2.0) >= 2.76
BuildRequires: pkgconfig(libadwaita-1) >= %adwaita_ver
BuildRequires: pkgconfig(gtk+-3.0) >= 3.22
BuildRequires: libphosh-devel

ExclusiveArch: aarch64

%description
Change the fan mode on the RG552.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install
install -pDm0644 90-rg552-fancontrol.rules %buildroot%_udevrulesdir/90-rg552-fancontrol.rules
%find_lang --with-gnome %name

%files -f %name.lang
%_libdir/phosh/plugins/libphosh-plugin-%name.so
%_libdir/phosh/plugins/%name.plugin
%_udevrulesdir/90-rg552-fancontrol.rules 
%_datadir/glib-2.0/schemas/mobi.phosh.plugins.rg552-fancontrol.gschema.xml
%_libdir/phosh/plugins/prefs/libphosh-plugin-prefs-rg552-fancontrol-quick-setting.so

%changelog
* Tue Dec  1 2026 Artyom Bystrov <arbars@altlinux.org> 0.2.0-alt1
- Total rework 
- Add slider for set fan speed manually
- Save user preferences to file

* Tue Jan 21 2025 Oleg Shchavelev <oleg@altlinux.org> 0.1.3-alt1
- New version 0.1.3
- Update build dependencies

* Sun Jan 05 2025 Oleg Shchavelev <oleg@altlinux.org> 0.1.2-alt1
- New version 0.1.2
- Update BuildRequires
- Changed group from 'Other' to 'System/Kernel and hardware'

* Fri Dec 06 2024 Oleg Shchavelev <oleg@altlinux.org> 0.1.1-alt1
- Initial build
