%define major 1.1
%define abiversion 5

Name: podofo
Version: %major.3
Release: alt1

Summary: PDF manipulation library and tools
Summary(ru_RU.UTF8): Библиотека и инструменты для работы с PDF

Packager: Vitaly Lipatov <lav@altlinux.ru>

License: LGPLv2-plus AND GPLv2-plus
Group: Office
URL: https://github.com/podofo/podofo

# Source-url: https://github.com/podofo/podofo/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Patch1: podofo-1.1.2-alt-txt2pdf-lines.patch
Patch2: podofo-1.1.2-alt-color-load-file.patch
Patch3: podofo-1.1.2-alt-sign-output.patch
Patch4: podofo-1.1.2-alt-imgextract-flate-dct.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++
BuildRequires: fontconfig-devel libfreetype-devel
BuildRequires: libfmt-devel
BuildRequires: libjpeg-devel libpng-devel libtiff-devel
BuildRequires: zlib-devel libxml2-devel libssl-devel

# Just to hide 'Package bzip2 was not found in the pkg-config search path.'
# See https://bugzilla.altlinux.org/30001
BuildRequires: bzlib-devel

%define libname lib%name%abiversion

Requires: %libname = %EVR
# podofocrop runs gs to get the bounding boxes
Requires: /usr/bin/gs

%description
PoDoFo is a library and a set of tools to work with the PDF file format.

%description -l ru_RU.UTF8
PoDoFo - это библиотека и набор инструментов для работы с файлами формата PDF.

%package -n %libname
Summary: PoDoFo library
Summary(ru_RU.UTF8): Библиотека PoDoFo
Group: System/Libraries

%description -n %libname
Library to work with PDF files.

%description -n %libname -l ru_RU.UTF8
Библиотека для работы с файлами формата PDF.

%package -n lib%name-devel
Summary: PoDoFo headers
Summary(ru_RU.UTF8): Заголовочные файлы PoDoFo
Group: Development/C
Requires: %libname = %EVR

%description -n lib%name-devel
Development files for the PoDoFo library.

%description -n lib%name-devel -l ru_RU.UTF8
Файлы, необходимые для разработки с использованием библиотеки PoDoFo.

%prep
%setup
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
subst "s|@PODOFO_VERSION@|%version|" src/podofo/libpodofo.pc.in
# fix broken copying rule
#mkdir test/TokenizerTest/objects

%build
# upstream renamed the option in 1.x and marks the tools unsupported
%cmake -DPODOFO_BUILD_UNSUPPORTED_TOOLS=ON \
    -DPODOFO_DEVENDOR_FMT=ON
%cmake_build

%install
%cmakeinstall_std
# upstream does not install the man pages of the tools
install -m 644 -D -t %buildroot%_man1dir man/*.1

%files
%doc README.md
%_bindir/podofo*
%_man1dir/podofo*.1*

%files -n %libname
%doc README.md AUTHORS.md CHANGELOG.md
%_libdir/libpodofo.so.%abiversion
%_libdir/libpodofo.so.%version

%files -n lib%name-devel
%_includedir/%name/
%_pkgconfigdir/libpodofo.pc
%_cmakedir/%name/
%_libdir/libpodofo.so

%changelog
* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 1.1.3-alt1
- new version 1.1.3
- update ABI SONAME to 5; dependent packages need rebuilds
- fixes:
  + GHSA-373f-63f7-xmvh: fix DCT image overflow on mismatched dimensions.
  + GHSA-6936-rp4g-6qpq: cap CID font width allocations.
  + GHSA-8r87-qgfw-x53f: cap decoded stream size.
  + GHSA-977f-69j9-mxw2: validate malformed signing context dumps.
  + GHSA-9cx7-pc3c-3m2f: bound malformed image decoding.
  + GHSA-9mv6-xh2r-xp6h: bound CMap range work and allocation.
  + GHSA-gcgw-rcj3-5r5m: validate image dimensions before DCT decoding.
  + GHSA-h2fg-3p95-qpgr: prevent page collection use-after-free.
  + GHSA-hqgh-2xx9-869p: bound PDF font and image parsing operations.
  + GHSA-jhhv-w9v7-j258: prevent recursive Form XObject use-after-free.
  + GHSA-m6vf-wm9f-8wr9: reject invalid CCITTFaxDecode columns.
  + GHSA-mjc7-vcp5-jw6g: bounds-check CIDFont width ranges.
  + GHSA-pp79-gj4p-q4h8: validate indexed PNG soft-mask decoding.
  + GHSA-r33j-65rv-35vp: check DecodeParms and Filter array lengths.
  + GHSA-r3h2-3g9p-m75q: validate FontStretch values before dereference.
  + GHSA-rgww-8j72-wh8r: check DecodeParms and Filter array lengths.
  + GHSA-rvfm-7v66-893j: handle images without a ColorSpace safely.
  + GHSA-vrr3-29rc-4236: bound PDF tree arrays and recursion.
  + GHSA-x2px-93r9-c7q7: bound TrueType compound glyph processing.
  + GHSA-x34j-xmwm-3f29: check DCT image dimensions before pixel writes.
  + GHSA-x9qx-2q5f-57mw: bounds-check CIDFont width ranges.

* Tue Oct 20 2026 Vitaly Lipatov <lav@altlinux.ru> 1.1.2-alt2
- podofotxt2pdf: fix text conversion (closes: #54605)
- podofocolor: fix reading of the input file (closes: #54606)
- podofoimgextract: fix Flate+DCT images (closes: #54610)
- podofosign: fix signing and output file (closes: #54612)
- install man pages of the tools (closes: #54604)
- require gs for podofocrop (closes: #47496)
- BuildRequires: use rpm-build-cmake instead of cmake

* Thu Sep 24 2026 Vitaly Lipatov <lav@altlinux.ru> 1.1.2-alt1
- new version 1.1.2
- build lib package as libpodofo4 (soname changed from 2 to 4)
- use PODOFO_BUILD_UNSUPPORTED_TOOLS, the option was renamed upstream
- drop obsolete cmake files relocation (upstream installs them to %_cmakedir)
- build with system fmtlib instead of the bundled copy (fixes i586 build)

* Sun Mar 08 2026 Vitaly Lipatov <lav@altlinux.ru> 0.10.5-alt1
- new version 0.10.5

* Tue Dec 03 2024 Vitaly Lipatov <lav@altlinux.ru> 0.10.4-alt1
- new version 0.10.4 (with rpmrb script)

* Wed Feb 28 2024 Vitaly Lipatov <lav@altlinux.ru> 0.10.3-alt1
- new version 0.10.3 (with rpmrb script)
- more strict paths in files section
- build lib package as libpodofo2

* Wed Feb 28 2024 Vitaly Lipatov <lav@altlinux.ru> 0.10.0-alt1
- the release is complete re-imagination of PoDoFo 0.9.x API in C++17,
  and it's API/ABI incompatible with the previous releases.
- cleanup spec, change URL and Source URL to github place

* Fri Dec 09 2022 Vitaly Lipatov <lav@altlinux.ru> 0.9.8-alt1
- new version 0.9.8 (with rpmrb script)
- CVE-2021-30469, CVE-2021-30470, CVE-2021-30471, CVE-2021-30472

* Mon Apr 19 2021 Vitaly Lipatov <lav@altlinux.ru> 0.9.7-alt1
- new version 0.9.7 (with rpmrb script)

* Mon Dec 10 2018 Vitaly Lipatov <lav@altlinux.ru> 0.9.6-alt2
- fix build with cmake 3.13.1 (ALT bug 35732)
- build with -D_FILE_OFFSET_BITS=64

* Thu Aug 30 2018 Vitaly Lipatov <lav@altlinux.ru> 0.9.6-alt1
- new version 0.9.6 (with rpmrb script)

* Tue May 09 2017 Vitaly Lipatov <lav@altlinux.ru> 0.9.5-alt1
- new version 0.9.5 (with rpmrb script)

* Sat Sep 24 2016 Vitaly Lipatov <lav@altlinux.ru> 0.9.4-alt1
- new version 0.9.4 (with rpmrb script)

* Sat Aug 22 2015 Vitaly Lipatov <lav@altlinux.ru> 0.9.3-alt1
- new version 0.9.3 (with rpmrb script)

* Thu Jan 16 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.9.1-alt1.1
- Fixed build

* Sun Aug 04 2013 Vitaly Lipatov <lav@altlinux.ru> 0.9.1-alt1
- new version 0.9.1 (with rpmrb script)

* Fri Oct 05 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.9.0-alt1.1
- Rebuilt with libtiff5
- Built with libpng15

* Mon Jun 11 2012 Vitaly Lipatov <lav@altlinux.ru> 0.9.0-alt1
- new version 0.9.0 (with rpmrb script)

* Tue Mar 22 2011 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.7.0-alt2.2
- Rebuilt for debuginfo

* Tue Nov 02 2010 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.7.0-alt2.1
- Rebuilt for soname set-versions

* Wed Feb 03 2010 Vitaly Lipatov <lav@altlinux.ru> 0.7.0-alt2
- cleanup spec
- fix build on x86_64

* Thu Jan 21 2010 Vyacheslav Dikonov <slava@altlinux.ru> 0.7.0-alt1
- ALT Linux build
