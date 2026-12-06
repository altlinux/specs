%define app org.libvips.vipsdisp

Summary: Tiny libvips / gtk+4 image viewer
Name: vipsdisp
Version: 4.2.1
Release: alt1
License: MIT
Group: Graphics
Url: https://github.com/jcupitt/vipsdisp
Source: %name-%version.tar
Patch: %name-%version-%release.patch

Packager: L.A. Kostis <lakostis@altlinux.org>

BuildRequires(pre): meson cmake
BuildRequires: libgnome-devel libvips-devel >= 8.19 libgtk4-devel

%description
This program displays an image with libvips and gtk+4. This is supposed to be a
slightly useful image viewer. It can display huge (many, many GB) images
quickly and without using much memory. It supports many scientific and
technical image formats, including TIFF, WEBP, JP2K, JXL, PNG, JPEG, SVS, MRXS,
OpenEXR, GIF, PDF, SVG, FITS, Matlab, NIfTI, Analyze, etc. It supports pixel
types from 1 bit mono to 128-bit double precision complex.

%prep
%setup -q
%patch -p1

%build
%meson
%meson_build -v

%install
%meson_install

%files
%doc README.md CHANGELOG.md
%_bindir/%name
%_iconsdir/hicolor/128x128/apps/%app.png
%_desktopdir/%app.desktop
%_datadir/glib-2.0/schemas/%app.gschema.xml
%_datadir/metainfo/%app.metainfo.xml

%changelog
* Sun Dec 06 2026 L.A. Kostis <lakostis@altlinux.ru> 4.2.1-alt1
- 4.2.1.
- BR: bump vips version.

* Tue Nov 17 2026 L.A. Kostis <lakostis@altlinux.ru> 4.2.0-alt1
- 4.2.0.

* Wed Jul 29 2026 L.A. Kostis <lakostis@altlinux.ru> 4.1.4-alt1
- 4.1.4.

* Wed Jan 28 2026 L.A. Kostis <lakostis@altlinux.ru> 4.1.3-alt1
- 4.1.3.

* Tue Sep 02 2025 L.A. Kostis <lakostis@altlinux.ru> 4.1.2-alt1
- 4.1.2.

* Thu Jun 19 2025 L.A. Kostis <lakostis@altlinux.ru> 4.0.0-alt1
- 4.0.0.

* Mon Nov 11 2024 L.A. Kostis <lakostis@altlinux.ru> 3.1.1-alt1
- 3.1.1.

* Tue Mar 12 2024 L.A. Kostis <lakostis@altlinux.ru> 3.0.4-alt1
- 3.0.4.

* Wed Jan 31 2024 L.A. Kostis <lakostis@altlinux.ru> 2.6.3-alt1
- 2.6.3.

* Thu Oct 26 2023 L.A. Kostis <lakostis@altlinux.ru> 2.6.1-alt1
- 2.6.1.

* Mon Sep 11 2023 L.A. Kostis <lakostis@altlinux.ru> 2.6.0-alt1
- 2.6.0.

* Mon Aug 07 2023 L.A. Kostis <lakostis@altlinux.ru> 2.5.1-alt1
- 2.5.1.

* Tue May 23 2023 L.A. Kostis <lakostis@altlinux.ru> 2.4.1-alt1
- Initial build for ALTLinux.

