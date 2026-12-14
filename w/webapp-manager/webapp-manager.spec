%define _unpackaged_files_terminate_build 1

Name: webapp-manager
Version: 1.4.10
Release: alt1

Summary: Run websites as if they were apps
License: GPL-3.0-or-later
Group: Networking/Other

Url: https://xapp-project.org
Vcs: https://github.com/linuxmint/webapp-manager

BuildArch: noarch

Source: %name-%version.tar

Patch: common-1.4.2-alt-fixes.patch

AutoProv: no

Requires: xapp-symbolic-icons

BuildRequires(pre): rpm-build-python3 rpm-build-gir rpm-build-kf6

%description
%summary.

%prep
%setup
subst 's|/usr/lib|%python3_sitelibdir|' usr/bin/%name
subst 's|__DEB_VERSION__|%version|' usr/lib/webapp-manager/webapp-manager.py

%patch -p1

%build
%make

%install
mkdir -p %buildroot%_bindir/
mkdir -p %buildroot%python3_sitelibdir/
mkdir -p %buildroot%_datadir/

cp -a usr/bin/* %buildroot%_bindir/
cp -a usr/lib/* %buildroot%python3_sitelibdir/
cp -a usr/share/* %buildroot%_datadir/

cp -a etc %buildroot%_sysconfdir/

%find_lang %name

%post
glib-compile-schemas /usr/share/glib-2.0/schemas

%files -f %name.lang
%doc README.md
%_bindir/%name
%python3_sitelibdir/%name/

%_iconsdir/*/*/*/*.svg
%_desktopdir/*

%_datadir/%name/
%_datadir/glib-2.0/schemas/org.x.webapp-manager.gschema.xml
%_K6xdgdir/webapps-webapps.directory

%config %_sysconfdir/xdg/menus/applications-merged/webapps.menu

%changelog
* Tue Dec 15 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.4.10-alt1
- 1.4.9 -> 1.4.10

* Thu Nov 26 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.4.9-alt1
- 1.4.8 -> 1.4.9

* Tue Nov 17 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.4.8-alt1
- 1.4.7 -> 1.4.8

* Wed Nov 11 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.4.7-alt1
- 1.4.6 -> 1.4.7
- changed URL and added VCS
- changed license

* Fri Sep 25 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.4.6-alt2
- builded without altlinux-menus

* Fri Jan 09 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.4.6-alt1
- 1.4.5 -> 1.4.6

* Sun Dec 14 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.4.5-alt2
- fix: the app doesn't include the icons

* Sat Dec 13 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.4.5-alt1
- 1.4.4 -> 1.4.5

* Fri Dec 12 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.4.4-alt1
- 1.4.3 -> 1.4.4

* Wed Aug 27 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.4.3-alt1
- 1.4.2 -> 1.4.3

* Wed Aug 13 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.4.2-alt3
- Fix version in webapp-manager

* Thu Aug 07 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.4.2-alt2
- Fix refresh update *.desktop file in application menu on KDE (ALT #55393)

* Fri Aug 01 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.4.2-alt1
- 1.4.1 -> 1.4.2

* Sat Jul 26 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.4.1-alt1
- 1.4.0 -> 1.4.1

* Thu Jul 03 2025 Aleksandr Shamaraev <shad@altlinux.org> 1.4.0-alt1
- 1.3.4 -> 1.4.0 (ALT #54981)

* Fri Feb 16 2024 Roman Alifanov <ximper@altlinux.org> 1.3.4-alt1
- Initial build for Sisyphus.
