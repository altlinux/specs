%define _unpackaged_files_terminate_build 1
%define oname io.m51.Gelly

Name: gelly
Version: 2.3.0
Release: alt1

Summary: A native music client for Jellyfin and Navidrome/Subsonic
License: GPL-3.0-or-later
Group: Sound

Url: https://github.com/Fingel/gelly
VCS: https://github.com/Fingel/gelly

Source: %name-%version.tar
Source1: vendor.tar

Patch: i18n-1.11.0-alt-fix.patch

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust pkgconfig(glib-2.0) pkgconfig(gio-2.0)
BuildRequires: pkgconfig(pango) pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(cairo-gobject) pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gtk4) pkgconfig(gstreamer-audio-1.0)
BuildRequires: pkgconfig(libadwaita-1) pkgconfig(dbus-1) gettext-tools
BuildRequires: libseccomp-devel /usr/bin/glib-compile-resources

%description
%summary. Built with Rust and GTK.

%prep
%setup -a1
%patch -p0
%rust_prep

%build
%rust_build
pushd resources
glib-compile-resources resources.gresource.xml
popd

%install
%rust_install

install -Dm 0644 resources/%oname.desktop %buildroot%_desktopdir/%oname.desktop
install -Dm 0644 resources/%oname.metainfo.xml %buildroot%_datadir/metainfo/%oname.metainfo.xml
install -Dm 0644 resources/%oname.gschema.xml %buildroot%_datadir/glib-2.0/schemas/%oname.gschema.xml
install -Dm 0644 resources/resources.gresource %buildroot%_datadir/%name/%oname.gresource
install -Dm 0644 resources/%oname.svg %buildroot%_iconsdir/hicolor/128x128/apps/%oname.svg

for locale in po/*.po; do
 dirname=$(basename "$locale" .po)
 mkdir -p %buildroot%_datadir/locale/${dirname}/LC_MESSAGES
 msgfmt -o "%buildroot%_datadir/locale/${dirname}/LC_MESSAGES/%name.mo" "$locale"
done

%find_lang --all-name %name

%files -f %name.lang
%doc *.md LICENSE
%_bindir/%name
%_desktopdir/%oname.desktop
%_datadir/metainfo/%oname.metainfo.xml
%_datadir/glib-2.0/schemas/%oname.*
%_datadir/%name/%oname.gresource
%_iconsdir/hicolor/128x128/apps/%oname.svg

%changelog
* Thu Dec 31 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.3.0-alt1
- 2.2.0 -> 2.3.0

* Mon Dec 07 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.2.0-alt1
- 2.1.0 -> 2.2.0

* Mon Nov 16 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.1.0-alt1
- 2.0.0 -> 2.1.0

* Sun Nov 01 2026 Aleksandr Shamaraev <shad@altlinux.org> 2.0.0-alt1
- 1.16.3 -> 2.0.0

* Fri Oct 09 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.16.3-alt1
- 1.15.0 -> 1.16.3

* Sun Oct 04 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.15.0-alt1
- 1.14.0 -> 1.15.0

* Wed Sep 23 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.14.0-alt1
- 1.13.0 -> 1.14.0

* Tue Sep 15 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.13.0-alt1
- 1.12.0 -> 1.13.0

* Wed Sep 09 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.12.0-alt1
- 1.11.1 -> 1.12.0

* Sat Sep 05 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.11.1-alt1
- 1.11.0 -> 1.11.1

* Sun Aug 23 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.11.0-alt1
- 1.10.0 -> 1.11.0

* Mon Aug 17 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.10.0-alt1
- 1.9.7 -> 1.10.0

* Sun Aug 09 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.9.7-alt1
- 1.9.6 -> 1.9.7

* Mon Aug 03 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.9.6-alt1
- 1.9.5 -> 1.9.6

* Wed Jul 29 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.9.5-alt1
- 1.9.4 -> 1.9.5

* Wed Jul 22 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.9.4-alt1
- 1.9.3 -> 1.9.4

* Fri Jul 17 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.9.3-alt1
- 1.9.2 -> 1.9.3

* Fri Jul 10 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.9.2-alt1
- 1.9.1 -> 1.9.2

* Wed Jul 08 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.9.1-alt1
- 1.9.0 -> 1.9.1

* Mon Jul 06 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.9.0-alt1
- 1.8.0 -> 1.9.0

* Fri Jun 26 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.8.0-alt1
- 1.7.0 -> 1.8.0

* Thu Jun 18 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.7.0-alt1
- automatic build: 1.6.2 -> 1.7.0

* Sun Jun 14 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.6.2-alt2
- fixed: locale path

* Sun Jun 14 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.6.2-alt1
- Initial build for ALT Linux.

