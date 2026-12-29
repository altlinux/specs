%define _unpackaged_files_terminate_build 1

Name: appmanager
Version: 4.0.3
Release: alt1

Summary: MacOS style AppImage installer and management application
License: GPL-3.0-or-later
Group: System/Configuration/Packaging
Url: https://github.com/kem-a/AppManager

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-build-vala

BuildRequires: meson
BuildRequires: vala-tools
BuildRequires: cmake
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(gnutls)
BuildRequires: pkgconfig(libseccomp)

Requires: /usr/bin/dwarfsextract
Requires: /usr/bin/unsquashfs
Requires: /usr/bin/zsync
Requires: /usr/bin/squashfuse
Requires: libfuse
Requires: /usr/bin/fusermount2
Requires: appimage-thumbnailer

ExclusiveArch: x86_64 aarch64

%description
AppManager lets you install or uninstall AppImages with a familiar
drag-and-drop workflow inspired by macOS. It handles desktop
integration, icon extraction, executable bits, and app updates.

%prep
%setup
%__subst 's/"fusermount"/"fusermount2"/' src/windows/main_window.vala
%__subst "s|Categories=.*|Categories=GNOME;GTK;Settings;PackageManager;|" data/app-manager.desktop.in

%build
%meson \
       -Dbundle_dwarfs=false \
       -Dbundle_zsync=false \
       -Dbundle_unsquashfs=false \
       -Dbundle_squashfuse=false \
       -Dseccomp=enabled \
       -Dwayland_security_context=enabled
%meson_build

%install
%meson_install

%find_lang app-manager

%files -f app-manager.lang
%doc LICENSE README.md
%_bindir/app-manager
%_desktopdir/*.desktop
%_iconsdir/hicolor/scalable/apps/*.svg
%_datadir/glib-2.0/schemas/com.github.AppManager.gschema.xml
%_datadir/glib-2.0/schemas/gschemas.compiled
%_datadir/metainfo/com.github.AppManager.metainfo.xml

%changelog
* Tue Dec 29 2026 Nikolay Strelkov <snk@altlinux.org> 4.0.3-alt1
- New version 4.0.3.

* Sat Dec 26 2026 Nikolay Strelkov <snk@altlinux.org> 4.0.2-alt1
- New version 4.0.2.

* Wed Dec 23 2026 Nikolay Strelkov <snk@altlinux.org> 4.0.1-alt1
- New version 4.0.1.

* Sun Dec 20 2026 Nikolay Strelkov <snk@altlinux.org> 4.0.0-alt1
- New version 4.0.0.

* Sun Nov 01 2026 Nikolay Strelkov <snk@altlinux.org> 3.8.0-alt2
- Spec refined.

* Fri Sep 04 2026 Nikolay Strelkov <snk@altlinux.org> 3.8.0-alt1
- New version 3.8.0.

* Thu Jul 23 2026 Nikolay Strelkov <snk@altlinux.org> 3.7.3-alt1
- New version 3.7.3.

* Wed Jul 15 2026 Nikolay Strelkov <snk@altlinux.org> 3.7.2-alt1
- Initial build for Sisyphus
