Name: libfreeimage-vpinball
Version: 3.19.0
Release: alt1

Summary: FreeImage fork with half-float support for Visual Pinball

License: GPL-2.0-only or GPL-3.0-only or FreeImage
Group: System/Libraries
URL: https://github.com/toxieainc/freeimage
# Consumer-pinned fork revision: b1613452a0c3849d43ac877b154cf51ff9e078d3
# Source-url: https://github.com/toxieainc/freeimage/archive/b1613452a0c3849d43ac877b154cf51ff9e078d3.tar.gz
Source: %name-%version.tar
Patch: freeimage-system-codecs.patch
Patch1: freeimage-vpinball-interface.patch
Patch2: CVE-2020-24292.patch
Patch3: CVE-2020-24293.patch
Patch4: CVE-2020-24295.patch
Patch5: CVE-2021-40263.patch
Patch6: CVE-2021-40266.patch
Patch7: CVE-2023-47995.patch
Patch8: CVE-2023-47997.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++ libjxr-devel libgomp-devel
BuildRequires: pkgconfig(libjpeg) pkgconfig(libpng) pkgconfig(libopenjp2)
BuildRequires: pkgconfig(libraw) pkgconfig(libtiff-4) pkgconfig(libwebpmux)
BuildRequires: pkgconfig(OpenEXR) pkgconfig(zlib)

%description
FreeImage image loading and saving library with the Visual Pinball fork's
half-float RGB and RGBA types. It uses system image codecs and a separate
library interface so it can coexist with the ordinary FreeImage packages.

%package -n libfreeimage-vpinball1
Summary: FreeImage fork runtime for Visual Pinball
Group: System/Libraries

%description -n libfreeimage-vpinball1
Runtime library of the FreeImage fork with half-float image support.

%package devel
Summary: Development files for the Visual Pinball FreeImage fork
Group: Development/C++

%description devel
Private headers, link library and pkg-config metadata for the Visual
Pinball FreeImage fork. Use pkg-config freeimage-vpinball to build clients.

%prep
%setup
%patch -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1
# Ensure no bundled image codec can enter the build.
rm -rf Source/Lib* Source/ZLib Source/OpenEXR

%build
%cmake -DCMAKE_BUILD_TYPE=RelWithDebInfo
%cmake_build

%install
%cmake_install

%files -n libfreeimage-vpinball1
%_libdir/libfreeimage-vpinball.so.1
%_libdir/libfreeimage-vpinball.so.1.*
%doc README.md license-fi.txt license-gplv2.txt license-gplv3.txt

%files devel
%_includedir/freeimage-vpinball/
%_libdir/libfreeimage-vpinball.so
%_pkgconfigdir/freeimage-vpinball.pc

%changelog
* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 3.19.0-alt1
- initial build of the coinstallable Visual Pinball fork.
- build from upstream commit b1613452.
- apply image decoder fixes (from Fedora packaging).
- fixes:
  + CVE-2020-24292: validate ICO bit depth
  + CVE-2020-24293: validate PSD thumbnail layout
  + CVE-2020-24295: validate PSD channel bounds
  + CVE-2021-40263: validate tiled TIFF row size
  + CVE-2021-40266: check TIFF palette allocation
  + CVE-2023-47995: validate JPEG dimensions
  + CVE-2023-47997: reject unsupported planar TIFF data
