# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

%def_disable snapshot

%define ver_major 3.4
%define gst_api_ver 1.0
%def_enable debug
%def_enable exiv2
%def_enable libbrasero
%def_enable web_albums
%def_enable libchamplain
%def_disable libopenraw

Name: pix
Version: 3.4.15
Release: alt4

Summary: An image viewer and browser utility.
License: GPL-2.0-or-later
Group: Graphics
URL: https://github.com/linuxmint/pix
VCS: https://github.com/linuxmint/pix.git

Source: %name-%version.tar
Patch: %name-%version-%release.patch

Obsoletes: pix-data < %EVR
Provides: pix-data = %EVR

# From configure.in
%define glib_ver 2.38.0
%define gtk_ver 3.10.0
%define clutter_gtk_ver 1.0.0
%define gst_ver 1.0
%define exiv2_ver 0.20
%define openraw_ver 0.0.8
%define brasero_ver 3.2.0
%define gnome_common_ver 2.8.0
%define webp_ver 0.2.0
%define champlain_ver 0.12.0
%define desktop_file_utils_ver 0.8

Requires: %name-data = %version-%release
Requires: xapps-icons
Requires: xapp-symbolic-icons

# From configure.in
BuildPreReq: glib2-devel >= %glib_ver
BuildPreReq: libgtk+3-devel >= %gtk_ver
BuildPreReq: libclutter-devel libclutter-gtk3-devel >= %clutter_gtk_ver
BuildPreReq: gstreamer%gst_api_ver-devel >= %gst_ver gst-plugins%gst_api_ver-devel >= %gst_ver

BuildRequires: libjpeg-devel libpng-devel libtiff-devel zlib-devel
BuildRequires: librsvg-devel intltool perl-XML-Parser gnome-common yelp-tools
BuildRequires: libgomp-devel
BuildRequires: pkgconfig(lcms2)
BuildRequires: pkgconfig(colord)
BuildRequires: pkgconfig(libjxl)
BuildRequires: pkgconfig(libheif)
BuildRequires: pkgconfig(libraw)
BuildRequires: gsettings-desktop-schemas-devel libwebp-devel >= %webp_ver
%{?_enable_libopenraw:BuildPreReq: libopenraw-gnome-devel >= %openraw_ver}
%{?_enable_libbrasero:BuildRequires: libbrasero-devel >= %brasero_ver}
%{?_enable_web_albums:BuildRequires: bison flex}
%{?_enable_libchamplain:BuildRequires: libchamplain-devel >= %champlain_ver}
BuildPreReq: meson
BuildRequires: pkgconfig(xapp)

%if_enabled exiv2
BuildPreReq: libexiv2-devel >= %exiv2_ver gcc-c++
%endif

BuildPreReq: libjpeg-devel libtiff-devel libXrender-devel libXext-devel libX11-devel
BuildPreReq: libXtst-devel libXxf86vm-devel gnome-doc-utils libXi-devel
BuildRequires: libSM-devel libICE-devel

BuildRequires: desktop-file-utils >= %desktop_file_utils_ver
BuildRequires: gnome-common >= %gnome_common_ver

%description
Pix is an image browser, viewer, organizer and editor.
It features some advanced tools, too:

   * Import images from a digital camera.
   * Slide Shows.
   * Set an image as Desktop background.
   * Create index image.
   * Rename images in series.
   * Convert image format.
   * Change images date and time.
   * JPEG lossless transformations.
   * Find duplicated images.

%package devel
Summary: pix development files
Group: Development/C
Requires: %name = %version-%release

%description devel
This package contains headers needed to build extensions for pix.

%prep
%setup
%patch -p1

%build
%meson -Dwebservices=false
%meson_build

%install
%meson_install

# Remove unsupported locales
rm -r %buildroot%_datadir/locale/sr@Latn

%find_lang --with-gnome %name

%files -f %name.lang
%_bindir/*
%dir %_libdir/pix/extensions
%_libdir/pix/extensions/*
%_desktopdir/pix*.desktop
%_datadir/%name/
%_iconsdir/hicolor/*/*/*
%config %_datadir/glib-2.0/schemas/*.xml
%_man1dir/pix.1.*
%doc AUTHORS NEWS README.md

%files devel
%_includedir/%name/
%_datadir/aclocal/pix.m4
%_libdir/pkgconfig/%name.pc

%changelog
* Fri Dec 25 2026 Anton Midyukov <antohami@altlinux.org> 3.4.15-alt4
- Rebuild with enable lcms2, colord, libjxl, libheif, libraw.

* Fri Dec 25 2026 Anton Midyukov <antohami@altlinux.org> 3.4.15-alt3
- Rebuild with -Dwebservices=false.

* Tue Dec 22 2026 Anton Midyukov <antohami@altlinux.org> 3.4.15-alt2
- Rebuild with pkgconfig(webkit2gtk-4.1) (Closes: 62027).

* Sun Dec 20 2026 Anton Midyukov <antohami@altlinux.org> 3.4.15-alt1
- New version 3.4.15.

* Sun Jan 11 2026 Anton Midyukov <antohami@altlinux.org> 3.4.10-alt1
- New version 3.4.10.

* Sun Dec 14 2025 Anton Midyukov <antohami@altlinux.org> 3.4.9-alt1
- New version 3.4.9.

* Fri Dec 13 2024 Anton Midyukov <antohami@altlinux.org> 3.4.4-alt1
- new version 3.4.4

* Thu Oct 31 2024 Anton Midyukov <antohami@altlinux.org> 3.4.3-alt1
- new version (3.4.3) with rpmgs script

* Sun Mar 03 2024 Vitaly Lipatov <lav@altlinux.ru> 3.2.2-alt2
- NMU: s/_enabled_libchamplain/_enable_libchamplain/

* Fri Jan 05 2024 Anton Midyukov <antohami@altlinux.org> 3.2.2-alt1
- new version (3.2.2) with rpmgs script

* Mon Dec 04 2023 Anton Midyukov <antohami@altlinux.org> 3.2.1-alt1
- new version (3.2.1) with rpmgs script
- remove data subpackage

* Fri Dec 01 2023 Anton Midyukov <antohami@altlinux.org> 3.2.0-alt1
- new version (3.2.0) with rpmgs script

* Wed Nov 8 2023 Vladimir Didenko <cow@altlinux.org> 3.0.2-alt2
- Update to 3.0.2-4-gd6edbd4 to support build with exiv 0.28

* Mon Jul 10 2023 Vladimir Didenko <cow@altlinux.org> 3.0.2-alt1
- 3.0.2

* Fri Jun 9 2023 Vladimir Didenko <cow@altlinux.org> 3.0.1-alt1
- 3.0.1

* Tue Jan 10 2023 Vladimir Didenko <cow@altlinux.org> 2.8.9-alt1
- 2.8.9

* Fri Dec 2 2022 Vladimir Didenko <cow@altlinux.org> 2.8.8-alt1
- 2.8.8

* Tue Aug 2 2022 Vladimir Didenko <cow@altlinux.org> 2.8.7-alt1
- 2.8.7

* Tue Jul 12 2022 Vladimir Didenko <cow@altlinux.org> 2.8.6-alt1
- 2.8.6

* Tue Jun 21 2022 Vladimir Didenko <cow@altlinux.org> 2.8.5-alt1
- 2.8.5

* Thu Jan 13 2022 Vladimir Didenko <cow@altlinux.org> 2.8.4-alt1
- 2.8.4

* Wed Dec 15 2021 Vladimir Didenko <cow@altlinux.org> 2.8.1-alt1
- 2.8.1-1-g8e01c62

* Mon Nov 29 2021 Vladimir Didenko <cow@altlinux.org> 2.8.0-alt1
- New version

* Tue Jun 29 2021 Vladimir Didenko <cow@altlinux.org> 2.6.5-alt1
- New version

* Thu Jun 17 2021 Vladimir Didenko <cow@altlinux.org> 2.6.4-alt1
- New version

* Tue Jan 12 2021 Vladimir Didenko <cow@altlinux.org> 2.6.3-alt1
- New version

* Tue Dec 22 2020 Vladimir Didenko <cow@altlinux.org> 2.6.2-alt1
- New version

* Fri Dec 11 2020 Vladimir Didenko <cow@altlinux.org> 2.6.1-alt1
- New version

* Thu Dec 3 2020 Vladimir Didenko <cow@altlinux.org> 2.6.0-alt1
- New version

* Fri Jul 3 2020 Vladimir Didenko <cow@altlinux.org> 2.4.11-alt1
- New version

* Tue Jun 9 2020 Vladimir Didenko <cow@altlinux.org> 2.4.9-alt1
- New version

* Mon Jun 1 2020 Vladimir Didenko <cow@altlinux.org> 2.4.8-alt2
- add xapps-icons to dependencies

* Thu May 14 2020 Vladimir Didenko <cow@altlinux.org> 2.4.8-alt1
- New version

* Wed Jan 8 2020 Vladimir Didenko <cow@altlinux.org> 2.4.5-alt1
- New version

* Tue Dec 17 2019 Vladimir Didenko <cow@altlinux.org> 2.4.3-alt1
- New version

* Thu Nov 28 2019 Vladimir Didenko <cow@altlinux.org> 2.4.1-alt1
- New version

* Wed Nov 20 2019 Vladimir Didenko <cow@altlinux.org> 2.4.0-alt1
- New version

* Wed Jul 31 2019 Vladimir Didenko <cow@altlinux.org> 2.2.1-alt1
- New version

* Wed Jun 26 2019 Vladimir Didenko <cow@altlinux.org> 2.2.0-alt1
- New version

* Tue Dec 25 2018 Vladimir Didenko <cow@altlinux.org> 2.0.3-alt1
- New version

* Wed Dec 5 2018 Vladimir Didenko <cow@altlinux.org> 2.0.1-alt1
- New version

* Wed Nov 21 2018 Vladimir Didenko <cow@altlinux.org> 2.0.0-alt1
- New version

* Wed Jul 4 2018 Vladimir Didenko <cow@altlinux.org> 1.8.2-alt1
- New version

* Wed Jun 13 2018 Vladimir Didenko <cow@altlinux.org> 1.8.1-alt1
- New version

* Mon May 7 2018 Vladimir Didenko <cow@altlinux.org> 1.8.0-alt1
- New version

* Thu Nov 23 2017 Vladimir Didenko <cow@altlinux.org> 1.6.2-alt1
- New version

* Fri Sep 8 2017 Vladimir Didenko <cow@altlinux.org> 1.4.5-alt1
- Initial build for Sisyphus
