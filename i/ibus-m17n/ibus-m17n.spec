Name:    ibus-m17n
Version: 1.4.43
Release: alt1
Group:   System/Libraries
Summary: The M17N engine for IBus platform
License: GPL-2.0+
URL: https://github.com/ibus/ibus-m17n

Source0: %name-%version.tar

BuildRequires: gettext-tools libasprintf-devel
BuildRequires: gcc-c++
BuildRequires: gnome-common
BuildRequires: libm17n-devel
BuildRequires: gtk3-demo libgail3-devel libgtk+3 libgtk+3-devel libgtk+3-gir-devel
BuildRequires: libibus-devel libibus-gir-devel

Requires: ibus python3-module-ibus-overrides
Requires: libm17n m17n-utils

%description
M17N engine for IBus input platform. It allows input of many languages using
the input table maps from m17n-db.

%prep
%setup

%build
NOCONFIGURE=1 ./autogen.sh
%configure --disable-static --with-gtk=3.0
# make -C po update-gmo
%make_build

%install
%makeinstall_std
%find_lang %name

%check
make check

%files -f %name.lang
%doc AUTHORS README
%_libexecdir/ibus-engine-m17n
%_libexecdir/ibus-setup-m17n
%_datadir/ibus-m17n
%_datadir/ibus/component/*
%_datadir/metainfo/*.metainfo.xml
%_desktopdir/ibus-setup-m17n.desktop
%_datadir/glib-2.0/schemas/org.freedesktop.ibus.engine.m17n.gschema.xml

%changelog
* Wed Dec 30 2026 Andrey Cherepanov <cas@altlinux.org> 1.4.43-alt1
- New version.

* Sun Nov 22 2026 Andrey Cherepanov <cas@altlinux.org> 1.4.42-alt1
- New version.

* Wed Oct 28 2026 Andrey Cherepanov <cas@altlinux.org> 1.4.41-alt1
- New version.

* Wed Jun 24 2026 Andrey Cherepanov <cas@altlinux.org> 1.4.40-alt1
- New version.

* Tue May 12 2026 Andrey Cherepanov <cas@altlinux.org> 1.4.39-alt1
- New version.

* Tue Feb 17 2026 Andrey Cherepanov <cas@altlinux.org> 1.4.38-alt1
- New version.

* Sat Dec 27 2025 Andrey Cherepanov <cas@altlinux.org> 1.4.37-alt1
- New version.

* Tue Apr 08 2025 Andrey Cherepanov <cas@altlinux.org> 1.4.36-alt1
- New version.

* Tue Jan 21 2025 Andrey Cherepanov <cas@altlinux.org> 1.4.35-alt1
- New version.

* Thu Nov 07 2024 Andrey Cherepanov <cas@altlinux.org> 1.4.34-alt1
- New version.

* Mon Oct 21 2024 Andrey Cherepanov <cas@altlinux.org> 1.4.33-alt1
- New version.

* Mon Sep 09 2024 Andrey Cherepanov <cas@altlinux.org> 1.4.32-alt1
- New version.

* Thu Jul 25 2024 Andrey Cherepanov <cas@altlinux.org> 1.4.31-alt1
- New version.

* Sun Jul 21 2024 Andrey Cherepanov <cas@altlinux.org> 1.4.30-alt1
- New version.

* Thu Apr 11 2024 Andrey Cherepanov <cas@altlinux.org> 1.4.29-alt1
- New version.

* Fri Feb 16 2024 Andrey Cherepanov <cas@altlinux.org> 1.4.28-alt1
- New version.

* Fri Dec 08 2023 Andrey Cherepanov <cas@altlinux.org> 1.4.27-alt1
- New version.

* Sat Nov 11 2023 Andrey Cherepanov <cas@altlinux.org> 1.4.24-alt1
- New version.

* Sat Oct 28 2023 Andrey Cherepanov <cas@altlinux.org> 1.4.23-alt1
- New version.

* Mon Aug 21 2023 Andrey Cherepanov <cas@altlinux.org> 1.4.22-alt1
- New version.

* Tue Aug 08 2023 Andrey Cherepanov <cas@altlinux.org> 1.4.21-alt1
- New version.

* Fri Aug 04 2023 Andrey Cherepanov <cas@altlinux.org> 1.4.20-alt1
- New version.

* Mon Feb 20 2023 Andrey Cherepanov <cas@altlinux.org> 1.4.19-alt1
- New version.

* Wed Dec 07 2022 Andrey Cherepanov <cas@altlinux.org> 1.4.18-alt1
- New version.

* Sun Sep 18 2022 Andrey Cherepanov <cas@altlinux.org> 1.4.17-alt1
- New version.

* Tue Sep 13 2022 Andrey Cherepanov <cas@altlinux.org> 1.4.13-alt1
- New version.

* Sat Sep 03 2022 Andrey Cherepanov <cas@altlinux.org> 1.4.11-alt1
- New version.

* Sat Aug 06 2022 Andrey Cherepanov <cas@altlinux.org> 1.4.10-alt1
- New version.

* Wed Jan 19 2022 Andrey Cherepanov <cas@altlinux.org> 1.4.9-alt1
- New version.

* Wed Oct 20 2021 Andrey Cherepanov <cas@altlinux.org> 1.4.8-alt1
- New version.

* Sun Aug 15 2021 Andrey Cherepanov <cas@altlinux.org> 1.4.7-alt1
- New version.

* Sat Jul 17 2021 Andrey Cherepanov <cas@altlinux.org> 1.4.6-alt1
- New version.

* Fri Apr 09 2021 Andrey Cherepanov <cas@altlinux.org> 1.4.5-alt1
- New version.

* Sat Jan 30 2021 Andrey Cherepanov <cas@altlinux.org> 1.4.4-alt1
- New version.

* Wed Jun 24 2020 Andrey Cherepanov <cas@altlinux.org> 1.4.3-alt1
- New version.
- Build from upstream tag.

* Mon Mar 23 2020 Andrey Cherepanov <cas@altlinux.org> 1.4.2-alt2
- Initial import to Sisyphus from Fedora.

