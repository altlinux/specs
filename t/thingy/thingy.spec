%define _unpackaged_files_terminate_build 1

Name: thingy
Version: 1.2.10
Release: alt1

Summary: Document Manager
License: GPL-3.0-or-later
Group: Graphical desktop/Other
URL: https://github.com/linuxmint/thingy

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel

Requires: typelib(XApp)
Requires: xapp-symbolic-icons
Requires: libgnome-desktop3-gir

BuildArch: noarch

Source: %name-%version.tar

%description
Thingy is used to quickly access recent and favorite documents.

It's an XApp so it can work in any distribution and many desktop
environments (Cinnamon, MATE, Xfce, GNOME, etc.).

%prep
%setup
sed -i "s/__DEB_VERSION__/%{version}/" usr/lib/thingy/thingy.py
sed -i 's|common-licenses/GPL|license/GPL-3.0-or-later|' usr/lib/thingy/thingy.py
sed -i 's|^Categories=.*|Categories=GTK;System;FileTools;|' generate_desktop_files usr/share/applications/thingy.desktop

%build
%make

%install
mkdir -p %buildroot/usr/
cp -arv usr/* %buildroot/usr/

%find_lang %name --all-name

%files -f %{name}.lang
%doc README.md
%_bindir/thingy
%_desktopdir/*.desktop
%_iconsdir/hicolor/*/*/*
%dir %_libexecdir/thingy
%_libexecdir/thingy/*
%_datadir/glib-2.0/schemas/*.gschema.xml
%dir %_datadir/thingy
%_datadir/thingy/*

%changelog
* Sun Dec 20 2026 Nikolay Strelkov <snk@altlinux.org> 1.2.10-alt1
- New version 1.2.10.

* Wed Nov 25 2026 Nikolay Strelkov <snk@altlinux.org> 1.2.9-alt1
- New version 1.2.9.

* Wed Nov 18 2026 Nikolay Strelkov <snk@altlinux.org> 1.2.8-alt1
- New version 1.2.8.

* Tue Sep 08 2026 Nikolay Strelkov <snk@altlinux.org> 1.2.7-alt1
- New version 1.2.7.

* Sun Sep 06 2026 Nikolay Strelkov <snk@altlinux.org> 1.2.6-alt1
- New version 1.2.6.

* Fri Jan 09 2026 Nikolay Strelkov <snk@altlinux.org> 1.2.4-alt2
- Switch to xapp-symbolic-icons (XSI).

* Thu Jan 08 2026 Nikolay Strelkov <snk@altlinux.org> 1.2.4-alt1
- New version 1.2.4.

* Sat Dec 13 2025 Nikolay Strelkov <snk@altlinux.org> 1.2.3-alt1
- New version 1.2.3.

* Sun Nov 23 2025 Nikolay Strelkov <snk@altlinux.org> 1.2.2-alt1
- New version 1.2.2.

* Fri Oct 17 2025 Nikolay Strelkov <snk@altlinux.org> 1.2.1-alt1
- Initial build for Sisyphus
