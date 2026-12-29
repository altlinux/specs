Name: deja-dup
Version: 50.3
Release: alt1

Summary: Simple backup tool and frontend for duplicity

License: GPLv3+
Group: Archiving/Other
Url: https://gitlab.gnome.org/World/deja-dup

# Source-url: https://gitlab.gnome.org/World/deja-dup/-/archive/%version/deja-dup-%version.tar.bz2
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson
BuildRequires: gettext gettext-tools desktop-file-utils intltool itstool
BuildRequires: libvala-devel >= 0.36 vala

BuildRequires: pkgconfig(libadwaita-1) >= 1.8
BuildRequires: pkgconfig(gio-2.0) >= 2.80
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gtk4) >= 4.18
BuildRequires: pkgconfig(json-glib-1.0) >= 1.2
BuildRequires: pkgconfig(packagekit-glib2) >= 1.2
BuildRequires: pkgconfig(libsecret-1) >= 0.18.6
BuildRequires: pkgconfig(libsoup-3.0) >= 3.0

BuildRequires: %_bindir/blueprint-compiler
BuildRequires: %_bindir/desktop-file-validate

#Requires: duplicity >= 0.7.14
# duplicity -V was broken before
Requires: duplicity >= 1.2.2-alt2

Requires: python3(gi)
#Requires: python3-module-pygobject3 python3-module-pygobject3-pygtkcompat

Requires: python3-module-pydrive2
Requires: fuse-gvfs

%description
DA.jA. Dup is a simple backup tool. It hides the complexity of doing backups the
'right way' (encrypted, off-site, and regular) and uses duplicity as the
backend.

Features:
 a.. Support for local, remote, or consumer cloud backup locations (Google Drive, etc)
 a.. Securely encrypts and compresses your data
 a.. Incrementally backs up, letting you restore from any particular backup
 a.. Schedules regular backups
 a.. Integrates well into your GNOME desktop

%prep
%setup

%build
%meson -Denable_borg=true \
    -Dgvfs_pkgs=gvfs-backends,python3-module-pygobject3 \
    -Dpydrive_pkgs=python3-module-pydrive2 \
    -Drequests_oauthlib_pkgs=python3-module-requests-oauthlib \
    %nil

%meson_build

%install
%meson_install
rm -f %buildroot/%_libdir/deja-dup/*.la

desktop-file-validate %buildroot/%_desktopdir/org.gnome.DejaDup.desktop
desktop-file-validate %buildroot/%_sysconfdir/xdg/autostart/org.gnome.DejaDup.Monitor.desktop

#appstream-util validate-relax --nonet %buildroot/%_datadir/metainfo/*.appdata.xml

%find_lang %name --with-gnome

%files -f %name.lang
%doc --no-dereference LICENSES/
%doc NEWS.md README.md
%_bindir/deja-dup
%_man1dir/deja-dup.1*
%_datadir/glib-2.0/schemas/org.gnome.DejaDup.gschema.xml
%_sysconfdir/xdg/autostart/org.gnome.DejaDup.Monitor.desktop
%_libdir/deja-dup/
%_libexecdir/deja-dup/
%_desktopdir/*.desktop
%_iconsdir/hicolor/*/apps/org.gnome.DejaDup*
%_datadir/dbus-1/services/org.gnome.DejaDup.service
%_datadir/metainfo/org.gnome.DejaDup.metainfo.xml
#_datadir/help/*

%changelog
* Mon Dec 28 2026 Vitaly Lipatov <lav@altlinux.ru> 50.3-alt1
- new version 50.3

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 50.2-alt1
- new version 50.2

* Tue May 05 2026 Vitaly Lipatov <lav@altlinux.ru> 50.1-alt1
- new version 50.1

* Wed Mar 11 2026 Vitaly Lipatov <lav@altlinux.ru> 49.3-alt1
- new version 49.3
- add blueprint-compiler to BuildRequires
- update minimum version requirements for libadwaita, gio, gtk4

* Thu May 22 2025 Vitaly Lipatov <lav@altlinux.ru> 48.2-alt1
- new version 48.2 (with rpmrb script)

* Mon Dec 02 2024 Vitaly Lipatov <lav@altlinux.ru> 47.0-alt1
- new version 47.0 (with rpmrb script)

* Mon Dec 25 2023 Vitaly Lipatov <lav@altlinux.ru> 45.2-alt1
- new version 45.2 (with rpmrb script)

* Sun Oct 01 2023 Vitaly Lipatov <lav@altlinux.ru> 45.1-alt1
- new version 45.1 (with rpmrb script)

* Tue May 30 2023 Vitaly Lipatov <lav@altlinux.ru> 44.2-alt1
- new version 44.2 (with rpmrb script)

* Sat May 06 2023 Vitaly Lipatov <lav@altlinux.ru> 44.1-alt3
- add requires: python3-module-pydrive2 (ALT bug 46081)

* Sun Apr 23 2023 Vitaly Lipatov <lav@altlinux.ru> 44.1-alt2
- update build requires, build with gtk4
- Requires: duplicity >= 1.2.2-alt2

* Sun Apr 23 2023 Vitaly Lipatov <lav@altlinux.ru> 44.1-alt1
- new version 44.1 (with rpmrb script)

* Sun Apr 23 2023 Vitaly Lipatov <lav@altlinux.ru> 42.8-alt2
- human build for ALT Sisyphus

* Wed Dec 29 2021 Igor Vlasenko <viy@altlinux.org> 42.8-alt1_2
- fixed build

* Wed Sep 02 2020 Igor Vlasenko <viy@altlinux.ru> 42.2-alt1_1
- update to new release by fcimport

* Mon Jul 06 2020 Igor Vlasenko <viy@altlinux.ru> 42.0-alt1_1
- update to new release by fcimport

* Sat Jun 13 2020 Igor Vlasenko <viy@altlinux.ru> 41.1-alt1_1
- update to new release by fcimport

* Thu Mar 05 2020 Igor Vlasenko <viy@altlinux.ru> 40.6-alt1_2
- update to new release by fcimport

* Thu Dec 26 2019 Igor Vlasenko <viy@altlinux.ru> 40.6-alt1_1
- update to new release by fcimport

* Wed Nov 20 2019 Igor Vlasenko <viy@altlinux.ru> 40.4-alt1_1
- update to new release by fcimport

* Tue Oct 29 2019 Igor Vlasenko <viy@altlinux.ru> 40.2-alt1_1
- update to new release by fcimport

* Sat Sep 28 2019 Igor Vlasenko <viy@altlinux.ru> 40.1-alt1_4
- update to new release by fcimport

* Tue Aug 06 2019 Igor Vlasenko <viy@altlinux.ru> 40.1-alt1_3
- update to new release by fcimport

* Sun Apr 21 2019 Igor Vlasenko <viy@altlinux.ru> 40.1-alt1_1
- update to new release by fcimport

* Thu Apr 11 2019 Igor Vlasenko <viy@altlinux.ru> 39.1-alt1_1
- update to new release by fcimport

* Fri Mar 08 2019 Igor Vlasenko <viy@altlinux.ru> 38.4-alt1_1
- update to new release by fcimport

* Fri Jan 25 2019 Igor Vlasenko <viy@altlinux.ru> 38.1-alt1_1
- update to new release by fcimport

* Thu Aug 22 2013 Igor Vlasenko <viy@altlinux.ru> 27.3.1-alt1_2
- update to new release by fcimport

* Mon Aug 05 2013 Igor Vlasenko <viy@altlinux.ru> 27.3.1-alt1_1
- update to new release by fcimport

* Tue Dec 18 2012 Igor Vlasenko <viy@altlinux.ru> 24.0-alt1_1
- initial fc import

