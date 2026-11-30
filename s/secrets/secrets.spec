%def_disable snapshot

%define ver_major 14
%define pypi_name gsecrets
%define xdg_name org.gnome.World.Secrets

%def_disable check

Name: secrets
Version: %ver_major.2
Release: alt1

Summary: A password manager for GNOME
License: GPL-3.0
Group: Graphical desktop/GNOME
Url: https://gitlab.gnome.org/World/secrets

Vcs: https://gitlab.gnome.org/World/secrets.git

%if_disabled snapshot
Source: %url/-/archive/%version/%name-%version.tar.gz
%else
Source: %name-%version.tar
%endif

%define glib_ver 2.80
%define gtk_ver 4.20
%define adwaita_ver 1.10
%define pygobject_ver 3.52
%define gtksource_api_ver 5
%define pykeepass_ver 4.2.0
%define pyotp_ver 2.4.0

Requires: python3-module-pygobject3 >= %pygobject_ver
Requires: typelib(Adw) = 1
Requires: typelib(GtkSource) = %gtksource_api_ver
Requires: yelp

BuildArch: noarch
%py3_provides %pypi_name

BuildRequires(pre): rpm-macros-meson rpm-build-python3 rpm-build-gir
BuildRequires: meson yelp-tools
BuildRequires: pkgconfig(gtk4) >= %gtk_ver
BuildRequires: pkgconfig(libadwaita-1) >= %adwaita_ver
BuildRequires: pkgconfig(gtksourceview-%gtksource_api_ver)
BuildRequires: pkgconfig(pygobject-3.0) >= %pygobject_ver
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: python3-module-pykeepass >= %pykeepass_ver
BuildRequires: python3-module-pyotp >= %pyotp_ver
BuildRequires: python3(validators)
BuildRequires: python3(zxcvbn_rs_py) python3(PyKCS11) python3(yubico)
%{?_enable_check:
BuildRequires: desktop-file-utils /usr/bin/appstreamcli
BuildRequires: python3(pytest) python3(gi) typelib(Gtk) = 4.0 ruff}

%description
A password manager which integrates perfectly with the GNOME desktop and
provides an easy and uncluttered interface for the management of password
databases.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install
%find_lang --with-gnome %name

%check
export PYTHONPATH=%buildroot%python3_sitelibdir_noarch
%__meson_test -v

%files -f %name.lang
%_bindir/%name
%_datadir/%name/
%_desktopdir/%xdg_name.desktop
%_datadir/glib-2.0/schemas/%xdg_name.gschema.xml
%_iconsdir/hicolor/*/apps/%{xdg_name}*.svg
%_datadir/metainfo/%xdg_name.metainfo.xml
%_datadir/mime/packages/%xdg_name.xml
%python3_sitelibdir_noarch/%pypi_name/
%doc README* CHANGELOG*

%changelog
* Sun Nov 29 2026 Yuri N. Sedunov <aris@altlinux.org> 14.2-alt1
- 14.2

* Sat Nov 21 2026 Yuri N. Sedunov <aris@altlinux.org> 14.1-alt1
- 14.1

* Thu Sep 24 2026 Yuri N. Sedunov <aris@altlinux.org> 14.0-alt1
- 14.0

* Wed May 27 2026 Yuri N. Sedunov <aris@altlinux.org> 13.0.1-alt1
- 13.0.1

* Mon Feb 23 2026 Yuri N. Sedunov <aris@altlinux.org> 12.3-alt1
- 12.3

* Wed Dec 24 2025 Yuri N. Sedunov <aris@altlinux.org> 12.2-alt1
- 12.2

* Sun Dec 14 2025 Yuri N. Sedunov <aris@altlinux.org> 12.1-alt1
- 12.1

* Tue Sep 16 2025 Yuri N. Sedunov <aris@altlinux.org> 12.0-alt1
- 12.0

* Mon Apr 14 2025 Yuri N. Sedunov <aris@altlinux.org> 11.1.1-alt1
- 11.1.1

* Sun Apr 06 2025 Yuri N. Sedunov <aris@altlinux.org> 11.0-alt1
- 11.0

* Fri Dec 27 2024 Yuri N. Sedunov <aris@altlinux.org> 10.4-alt1
- 10.4

* Tue Dec 17 2024 Yuri N. Sedunov <aris@altlinux.org> 10.3-alt1.1
- applied upstream fix for zxcvbn-rs-py-0.2.0

* Tue Nov 12 2024 Yuri N. Sedunov <aris@altlinux.org> 10.3-alt1
- 10.3

* Fri Oct 18 2024 Yuri N. Sedunov <aris@altlinux.org> 10.2-alt1
- updated to 10.2-2-g3bd81d06

* Sat Sep 21 2024 Yuri N. Sedunov <aris@altlinux.org> 10.1-alt1
- 10.1

* Sun Jul 14 2024 Yuri N. Sedunov <aris@altlinux.org> 9.6-alt1
- 9.6

* Sun Jun 23 2024 Yuri N. Sedunov <aris@altlinux.org> 9.5-alt1
- 9.5

* Sat May 04 2024 Yuri N. Sedunov <aris@altlinux.org> 9.4-alt1
- updated to 9.4-1-gf121ced7

* Mon Apr 01 2024 Yuri N. Sedunov <aris@altlinux.org> 9.3-alt1
- updated to 9.3-3-g402a759f

* Tue Mar 26 2024 Yuri N. Sedunov <aris@altlinux.org> 9.2-alt1
- 9.2

* Mon Mar 25 2024 Yuri N. Sedunov <aris@altlinux.org> 9.1-alt1
- updated to 9.1-2-gc1637e02

* Thu Mar 21 2024 Yuri N. Sedunov <aris@altlinux.org> 9.0-alt1
- 9.0

* Fri Sep 22 2023 Yuri N. Sedunov <aris@altlinux.org> 8.0-alt1
- 8.0

* Wed Jun 28 2023 Yuri N. Sedunov <aris@altlinux.org> 7.3-alt1
- first build for Sisyphus


