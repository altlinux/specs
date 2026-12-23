Name: xfce4-places-plugin
Version: 1.9.1
Release: alt1

Summary: This plugin is a menu with quick access to folders, documents, and removable media
License: GPLv2+
Group: Graphical desktop/XFce
Url: https://docs.xfce.org/panel-plugins/xfce4-places-plugin/start
Packager: Xfce Team <xfce@packages.altlinux.org>

Vcs: https://gitlab.xfce.org/panel-plugins/xfce4-places-plugin.git
Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): meson rpm-macros-meson >= 1.3.1-alt1
BuildRequires(pre): rpm-build-xfce4 >= 0.6.0-alt1 xfce4-dev-tools
BuildRequires: libxfce4panel-gtk3-devel >= 4.18.0 libxfce4ui-gtk3-devel libxfce4util-devel
%if_xfce4_need_exo
BuildRequires: libexo-gtk3-devel
# libexo-gtk3 4.20.0-alt2 has backported patches
Requires: libexo-gtk3 >= 4.20.0-alt2
%endif
BuildRequires: libxfconf-devel
BuildRequires: libgio-devel libnotify-devel

Requires: xfce4-panel

%define _unpackaged_files_terminate_build 1

%description
This xfce4-places-plugin brings much of the functionality of GNOME's
Places menu to Xfce.
The plugin looks a lot like a launcher with multiple items in a menu.
The main "launcher" button opens up Thunar at the user's home directory.
The arrow button opens up a menu with two sections: system-defined
locations and user-defined locations.
The system-defined locations are consistent with Thunar (including their
icons).
For user-defined bookmarks, the plugin reads the ~/.gtk-bookmarks file
so that it shares bookmarks with Thunar, Nautilus, the GNOME Panel, etc.

%prep
%setup
%patch -p1

%build
%meson \
	-Dlibnotify=enabled
%meson_build -v

%install
%meson_install
%find_lang %name

%files -f %name.lang
%doc README.md AUTHORS NEWS
%_bindir/xfce4-popup-places
%_libdir/xfce4/panel/plugins/*
%_datadir/xfce4/panel/plugins/*.desktop

%changelog
* Wed Dec 23 2026 Mikhail Efremov <sem@altlinux.org> 1.9.1-alt1
- Updated to 1.9.1.

* Sun Nov 15 2026 Mikhail Efremov <sem@altlinux.org> 1.9.0-alt3
- Quote path passed to the file manager (closes: #61321).

* Tue Jan 20 2026 Mikhail Efremov <sem@altlinux.org> 1.9.0-alt2
- Rebuilt with libxfce4ui-4.21.

* Wed May 21 2025 Mikhail Efremov <sem@altlinux.org> 1.9.0-alt1
- Switched to meson build.
- Updated to 1.9.0.

* Thu Dec 26 2024 Mikhail Efremov <sem@altlinux.org> 1.8.4-alt1
- Updated to 1.8.4.

* Wed Nov 16 2022 Mikhail Efremov <sem@altlinux.org> 1.8.3-alt1
- Updated to 1.8.3 (closes: #43933).

* Tue Sep 20 2022 Mikhail Efremov <sem@altlinux.org> 1.8.2-alt1
- Dropped libxml2-devel from BR.
- Added Vcs tag.
- Updated Url tag.
- Don't use rpm-build-licenses.
- Updated to 1.8.2.

* Mon Aug 12 2019 Mikhail Efremov <sem@altlinux.org> 1.8.1-alt1
- Updated to 1.8.1.

* Mon May 13 2019 Mikhail Efremov <sem@altlinux.org> 1.8.0-alt1
- Updated to 1.8.0.

* Thu Aug 16 2018 Mikhail Efremov <sem@altlinux.org> 1.7.0-alt2
- Patch from upstream:
  + Bug 11939:  xfce4-places-plugin 1.7.0 crashes with undefined
    symbol
- Rebuild with libxfconf-0.so.3.
- Add libxfconf-devel to BR.
- Update url.
- Use _unpackaged_files_terminate_build.
- Enable debug (minimum level).

* Fri Mar 06 2015 Mikhail Efremov <sem@altlinux.org> 1.7.0-alt1
- Updated to 1.7.0.

* Tue Nov 26 2013 Mikhail Efremov <sem@altlinux.org> 1.6.0-alt1
- Fix Xfce name (XFCE -> Xfce).
- Updated to 1.6.0.

* Fri Sep 28 2012 Mikhail Efremov <sem@altlinux.org> 1.5.0-alt1
- Updated to 1.5.0.

* Tue Aug 28 2012 Mikhail Efremov <sem@altlinux.org> 1.4.0-alt1
- Updated to 1.4.0.

* Fri Apr 13 2012 Mikhail Efremov <sem@altlinux.org> 1.3.0-alt1
- Updated to 1.3.0.

* Wed Jan 11 2012 Mikhail Efremov <sem@altlinux.org> 1.2.0-alt4.git20110107
- Rebuild with xfce4-panel-4.9.

* Thu Sep 01 2011 Mikhail Efremov <sem@altlinux.org> 1.2.0-alt3.git20110107
- Rebuild for libnotify 0.7.

* Mon Mar 21 2011 Mikhail Efremov <sem@altlinux.org> 1.2.0-alt2.git20110107
- Don't to package Changelog.
- Really fix implicit DSO linking.
- Port to gio (patch from Xfce bug #6663).
- Port to libxfce4ui (patch from Xfce bug #7317).
- Updated from upstream's git.

* Tue Feb 08 2011 Mikhail Efremov <sem@altlinux.org> 1.2.0-alt1
- Fix desktop file path for xfce4-panel >= 4.8.
- Add patches from Fedora.
- Spec updated, tar.bz2 -> tar.
- Updated to 1.2.0.

* Fri May 08 2009 Ilya Mashkin <oddity@altlinux.ru> 1.0.0-alt2
- rebuild, update requires

* Sat Jan 05 2008 Eugene Ostapets <eostapets@altlinux.ru> 1.0.0-alt1
- new version
- add watch file

* Thu May 03 2007 Eugene Ostapets <eostapets@altlinux.ru> 0.2.0-alt1
- first build

