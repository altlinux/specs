%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%def_without check

Name: musacad
Version: 0.12.0
Release: alt2

Summary: High-performance, multi-threaded 2D CAD in modern C++23
License: LGPL-3.0-or-later
Group: Engineering
Url: https://github.com/MusaCAD/MusaCAD

Source: %name-%version.tar

Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: pkgconfig(Qt6)
BuildRequires: pkgconfig(cups)
BuildRequires: pkgconfig(vulkan)
BuildRequires: /usr/bin/glslc
BuildRequires: /usr/bin/glslangValidator

%if_with check
BuildRequires: ctest
BuildRequires: catch-devel
%endif

Requires: libredwg
Requires: libqt6-svg

ExcludeArch: %ix86

%description
Musa CAD is a fast, modern 2D CAD application. It mirrors AutoCAD's UI layout,
command line, and classic shortcuts, on a multi-threaded, GPU-accelerated,
data-oriented core targeting a smooth 144 Hz+ viewport.

Features:

* 2D drafting: lines, polylines, circles, arcs, rectangles, hatches;
* Full Modify suite: move, copy, rotate, mirror, scale, offset, trim, fillet, array;
* Dimensions, leaders, and text (TrueType and stroke fonts);
* Blocks, layers, linetypes, and a Properties palette with MATCHPROP;
* Dynamic input on the canvas and multi-document tabs;
* DXF read/write built in; DWG via an external converter;
* PDF / print plotting with true vector output.

%prep
%setup
%__subst "s|assets/branding/||" README.md
%__subst "s|assets/screenshots/||g" README.md
%patch -p1

%build
%cmake \
       -DCMAKE_BUILD_TYPE=Release \
       -DMUSACAD_BUILD_DEV_TOOLS=OFF \
%if_with check
       -DMUSACAD_BUILD_TESTS=ON
%else
       -DMUSACAD_BUILD_TESTS=OFF
%endif
%cmake_build

%install
%cmake_install

%check
%ctest

%files
%doc README.md
%doc assets/branding/musacad_logo.svg assets/screenshots/*.png
%doc CONTRIBUTORS.md docs
%doc LICENSE COPYING COPYING.LESSER
%_bindir/musacad
%_bindir/musacad_app
%_desktopdir/org.musacad.MusaCAD.desktop
%_iconsdir/hicolor/scalable/apps/org.musacad.MusaCAD.svg
%_datadir/metainfo/org.musacad.MusaCAD.metainfo.xml
%_datadir/mime/packages/org.musacad.MusaCAD.xml

%changelog
* Wed Dec 30 2026 Nikolay Strelkov <snk@altlinux.org> 0.12.0-alt2
- Added libqt6-svg to Requires for icons.

* Sun Dec 27 2026 Nikolay Strelkov <snk@altlinux.org> 0.12.0-alt1
- New version 0.12.0.

* Wed Dec 23 2026 Nikolay Strelkov <snk@altlinux.org> 0.11.0-alt1
- New version 0.11.0.

* Sat Dec 05 2026 Nikolay Strelkov <snk@altlinux.org> 0.10.0-alt1
- New version 0.10.0.

* Sat Nov 14 2026 Nikolay Strelkov <snk@altlinux.org> 0.9.0-alt1
- New version 0.9.0.

* Sun Nov 01 2026 Nikolay Strelkov <snk@altlinux.org> 0.7.0-alt2
- Spec refined.

* Sun Oct 11 2026 Nikolay Strelkov <snk@altlinux.org> 0.7.0-alt1
- New version 0.7.0.

* Sat Oct 03 2026 Nikolay Strelkov <snk@altlinux.org> 0.6.0-alt1
- New version 0.6.0.

* Mon Sep 28 2026 Nikolay Strelkov <snk@altlinux.org> 0.5.0-alt1
- Initial build for Sisyphus
