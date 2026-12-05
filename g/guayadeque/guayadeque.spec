# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

# wx-config
%global wxversion 3.2

%define app_id org.guayadeque.Guayadeque

Name: guayadeque
Version: 1.1.1
Release: alt1
Summary: Music player
License: GPL-3.0-or-later and BSD and LGPL-2.0-or-later and wxWidgets
URL: https://guayadeque.org/
VCS: https://codeberg.org/thothix/guayadeque.git
Group: Sound

Source: %name-%version.tar
Patch: xdg-open.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: gcc-c++
BuildRequires: rpm-build-cmake
BuildRequires: cmake
BuildRequires: pkgconfig(jsoncpp)
BuildRequires: libtag-devel
BuildRequires: libcurl-devel
BuildRequires: libgpod-devel
BuildRequires: pkgconfig(gstreamer-app-1.0)
BuildRequires: pkgconfig(gstreamer-pbutils-1.0)
BuildRequires: desktop-file-utils
BuildRequires: libappstream-glib
BuildRequires: libwxGTK3.2-devel
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: libwxsqlite3-devel
BuildRequires: libdbus-devel
BuildRequires: libicu-devel

%description
Guayadeque is a music management program designed for all music enthusiasts. It
is Full Featured Linux media player that can easily manage large collections
and uses the Gstreamer media framework.

%prep
%setup
%patch -p2

%build
%cmake \
 -DCMAKE_BUILD_TYPE='Release' \
 -DCMAKE_EXE_LINKER_FLAGS:STRING=-lwx_gtk3u_aui-%wxversion \
 -DCMAKE_CXX_FLAGS="%optflags"

%cmake_build

%install
%cmake_install

%find_lang %name

%check
desktop-file-validate %buildroot%_datadir/applications/%app_id.desktop
appstream-util validate-relax --nonet %buildroot%_datadir/metainfo/%app_id.metainfo.xml

%files -f %name.lang
%doc LICENSE RADIOS.md README.md
%_docdir/%name
%_bindir/guayadeque
%dir %_datadir/guayadeque
%_datadir/guayadeque/*.conf
%_datadir/guayadeque/*.xml
%dir %_datadir/guayadeque/Radios
%exclude %_datadir/guayadeque/Radios/*.xml
%_iconsdir/hicolor/*/apps/guayadeque.png
%_desktopdir/%app_id.desktop
%_datadir/metainfo/%app_id.metainfo.xml

%changelog
* Sat Dec 05 2026 Anton Midyukov <antohami@altlinux.org> 1.1.1-alt1
- New version 1.1.1.

* Sat Oct 17 2026 Anton Midyukov <antohami@altlinux.org> 1.0.2-alt1
- New version 1.0.2.

* Sun Sep 27 2026 Anton Midyukov <antohami@altlinux.org> 0.7.7-alt1
- New version 0.7.7.

* Sat Aug 22 2026 Anton Midyukov <antohami@altlinux.org> 0.7.6-alt1
- New version 0.7.6.

* Mon Jan 05 2026 Anton Midyukov <antohami@altlinux.org> 0.7.5-alt1
- New version 0.7.5.

* Sun Dec 14 2025 Anton Midyukov <antohami@altlinux.org> 0.7.4-alt1
- New version 0.7.4.

* Thu Nov 27 2025 Anton Midyukov <antohami@altlinux.org> 0.7.3-alt1
- New version 0.7.3.

* Fri Jul 11 2025 Anton Midyukov <antohami@altlinux.org> 0.7.2-alt1
- New version 0.7.2.

* Mon Mar 03 2025 Anton Midyukov <antohami@altlinux.org> 0.7.0-alt1
- New version (0.7.0.
- Add VCS tag.

* Fri Oct 11 2024 Anton Midyukov <antohami@altlinux.org> 0.5.3-alt1
- New version 0.5.3.

* Fri Mar 17 2023 Anton Midyukov <antohami@altlinux.org> 0.4.7-alt1
- Initial build.
