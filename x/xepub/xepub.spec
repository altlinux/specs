%define _unpackaged_files_terminate_build 1

%def_with check

Name: xepub
Version: 1.0.9
Release: alt1

Summary: EPUB reader for the Linux desktop
License: GPL-3.0-or-later
Group: Graphical desktop/Other
Url: https://github.com/xapp-project/xepub

Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-build-python3

BuildRequires: meson
BuildRequires: cmake
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: /usr/bin/gtk4-update-icon-cache

%filter_from_requires /python3(window)/d

Requires: xapp-symbolic-icons

%description
EPUB reader for the Linux desktop.

Xepub is a secure, comfortable, paginated EPUB reader.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install

%find_lang %name

%check
%meson_test

%files -f %{name}.lang
%doc README.md SECURITY.md
%_bindir/xepub
%_desktopdir/org.x.Xepub.desktop
%_datadir/glib-2.0/schemas/org.x.xepub.gschema.xml
%_iconsdir/hicolor/scalable/apps/xepub.svg
%dir %_datadir/xepub
%_datadir/xepub/epub.py
%_datadir/xepub/main.py
%_datadir/xepub/paginator.py
%_datadir/xepub/preferences.py
%_datadir/xepub/state.py
%_datadir/xepub/window.py
%_datadir/xepub/window.ui

%changelog
* Sat Dec 19 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.9-alt1
- New version 1.0.9.

* Sat Dec 12 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.8-alt1
- New version 1.0.8.

* Wed Nov 25 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.6-alt1
- New version 1.0.6.

* Wed Nov 18 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.5-alt1
- New version 1.0.5.

* Sat Nov 07 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.3-alt1
- New version 1.0.3.

* Sun Nov 01 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.2-alt2
- Spec refined.

* Wed Sep 23 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.2-alt1
- New version 1.0.2.

* Sat Sep 12 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.1-alt1
- Initial build for Sisyphus
