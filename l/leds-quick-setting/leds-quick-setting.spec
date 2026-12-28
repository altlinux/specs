%define _tmpconfdir /usr/lib/tmpfiles.d
%define adwaita_ver 1.0.0
Name: leds-quick-setting
Version: 0.3.0
Release: alt1

Summary: Control the decorative LEDs
License: GPL-3.0-or-later
Group: System/Kernel and hardware

Url: https://altlinux.space/arbars/leds-quick-setting
Vcs: https://altlinux.space/arbars/leds-quick-setting
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson
BuildRequires: pkgconfig(gobject-2.0) >= 2.76
BuildRequires: pkgconfig(gio-2.0) >= 2.76
BuildRequires: pkgconfig(gtk+-3.0) >= 3.22
BuildRequires: pkgconfig(gtk4) >= 4.12
BuildRequires: pkgconfig(libadwaita-1) >= %adwaita_ver
BuildRequires: pkgconfig(systemd)
BuildRequires: libphosh-devel

ExclusiveArch: aarch64

%description
Phosh quick setting plugin to control the decorative LEDs of gaming
handhelds.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install
%find_lang --with-gnome %name
install -pDm0644 90-leds.rules %buildroot%_udevrulesdir/90-leds.rules


%files -f %name.lang
%_libdir/phosh/plugins/libphosh-plugin-%name.so
%_libdir/phosh/plugins/%name.plugin
%_libdir/phosh/plugins/prefs/libphosh-plugin-prefs-%name.so
%_libexecdir/leds-quick-setting-boot-apply
%_unitdir/leds-quick-setting-boot-apply.service
%_tmpconfdir/leds-quick-setting.conf
%_datadir/glib-2.0/schemas/mobi.phosh.plugins.leds.gschema.xml
%_udevrulesdir/90-leds.rules

%post
glib-compile-schemas %_datadir/glib-2.0/schemas &>/dev/null ||:
%systemd_post leds-quick-setting-boot-apply.service

%preun
%systemd_preun leds-quick-setting-boot-apply.service

%postun
glib-compile-schemas %_datadir/glib-2.0/schemas &>/dev/null ||:

%changelog
* Fri Nov 20 2026 Artyom Bystrov <arbars@altlinux.org> 0.3.0-alt1
- Add battery level effect for GameMT E6 Plus leds
- Add russian translation

* Wed Nov 18 2026 Artyom Bystrov <arbars@altlinux.org> 0.2.0-alt1
- Add Retroid Pocket 5 support
- Add effects plugin system

* Fri Nov 14 2026 Artyom Bystrov <arbars@altlinux.org> 0.1.0-alt1
- Initial build
