%set_autoconf_version 2.71
%def_disable static
%define oname zvbi

Name: libzvbi
Version: 0.2.47
Release: alt1

Summary: Raw VBI, Teletext and Closed Caption decoding library

License: GPL
Group: Video
Url: https://github.com/zapping-vbi/zvbi

# Source-url: https://github.com/zapping-vbi/zvbi/archive/refs/tags/v%version.tar.gz
Source: %oname-%version.tar.gz

Patch1: libzvbi-0.2.31-linkage_fix.patch
Patch2: libzvbi-parallel-fonts.patch

BuildRequires: doxygen libpng-devel zlib-devel libX11-devel intltool libICE-devel
# for build tests
BuildRequires: gcc-c++

%if_enabled static
BuildRequires: glibc-devel-static
%endif

%description
This library provides routines to

VBI stands for Vertical Blanking Interval, a gap between the image
data transmitted in an analog video signal. This gap is used to
transmit AM modulated data for various data services like Teletext and
Closed Caption.

The zvbi library provides routines to:
* read from raw VBI sampling devices (both V4L and V4L2 API are supported),
* a versatile raw vbi bit slicer,
* decoders for various data services and basic search,
* demodulate raw to sliced VBI data,
* interpret the data of several popular services.
* render and export functions for text pages.

The library is the vbi decoding backbone of the Zapping Gnome TV viewer
and Zapzilla Teletext browser.

%package devel
Summary: Header files for developing apps which will use libzvbi
Group: Development/C
Requires: %name = %version-%release

%description devel
Header files and static library of bzip2 functions, for developing apps which
will use the zvbi library (aka libzvbi)

%if_enabled static
%package devel-static
Summary: Static library for developing apps which will use libzvbi
Group: Development/C
Requires: %name-devel = %EVR

%description devel-static
Static library of bzip2 functions, for developing apps which
will use the zvbi library (aka libzvbi)
%endif

%prep
%setup -n %oname-%version
%patch1 -p1
%patch2 -p1

%build
%autoreconf

%configure \
	%{subst_enable static} \
	--with-x \
	--enable-v4l \
	--enable-dvb \
	--disable-rpath \
	--enable-bktr \
	--enable-proxy \
	--with-libintl-prefix=%prefix

grep -q "^#define HAVE_LIBPNG 1$" config.h
%make_build

%check
%make_build check

%install
%makeinstall_std
%find_lang %oname

%files -f %oname.lang
%doc AUTHORS NEWS README.md
%_bindir/zvbi*
%_sbindir/zvbi*
%_libdir/libzvbi*.so.*
%_man1dir/zvbi*

%files devel
%doc BUGS ChangeLog TODO doc/html
%_libdir/lib*.so
%_includedir/libzvbi.h
%_pkgconfigdir/zvbi*

%if_enabled static
%files devel-static
%_libdir/lib*.a
%endif

%changelog
* Mon Dec 28 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.47-alt1
- New version 0.2.47.
- Fix parallel build of caption and teletext fonts.
- Fixes:
  + GHSA-v8jc-895h-pqxf: Fix out-of-bounds access in decoding.
  + GHSA-8fq3-f7gj-3r43: Fix out-of-bounds access in decoding.

* Tue Oct 27 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.46-alt1
- New version 0.2.46.

* Fri Oct 09 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.45-alt1
- new version 0.2.45.
- (GHSA-86rm-g7qf-j2fh) SECURITY: fix out-of-bounds read and write.
- Update upstream source URL and run upstream tests.

* Tue Oct 07 2025 Alexander Danilov <admsasha@altlinux.org> 0.2.44-alt1
- Version 0.2.44

* Thu May 29 2025 Alexander Danilov <admsasha@altlinux.org>  0.2.35-alt3
- Applied upstream patch (fixed CVE-2025-2176).

* Thu Jun 25 2020 Vitaly Lipatov <lav@altlinux.ru> 0.2.35-alt2
- NMU: drop Obsoleted/Provides: %name
- drop cvs from BR:
- cleanup spec

* Fri Sep 12 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.2.35-alt1
- Version 0.2.35

* Fri Sep 28 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.2.33-alt4
- Rebuilt with libpng15

* Thu Oct 28 2010 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.2.33-alt3
- Rebuilt for soname set-versions

* Tue Mar 09 2010 Konstantin Pavlov <thresh@altlinux.org> 0.2.33-alt2
- Fix FTBFS on current Sisyphus.
- Spec cleanup.

* Wed Jan 07 2009 Vitaly Lipatov <lav@altlinux.ru> 0.2.33-alt1
- new version 0.2.33 (with rpmrb script)
- change packager, rename to libzvbi
- rewrote spec, update buildreq

* Sun Dec 10 2006 Vitaly Lipatov <lav@altlinux.ru> 0.2.24-alt0.1
- new version 0.2.24
- fix static build

* Sun Jul 02 2006 Vitaly Lipatov <lav@altlinux.ru> 0.2.22-alt0.1
- NMU: new version 0.2.22
- remove COPYING from docs

* Thu Jun 09 2005 Yehuda Ben-Yosef <ilar@altlinux.ru> 0.2.16-alt1
- 0.2.16

* Mon Jan 03 2005 Yehuda Ben-Yosef <ilar@altlinux.ru> 0.2.11-alt1
- 0.2.11

* Sun Jul 11 2004 Vitaly Lipatov <lav@altlinux.ru> 0.2.8-alt1.1
- locale files is moved to libzvbi package (bug #4453)
- libunicode require dropped (it is obsoleted from 2002-06-08)

* Tue Jun 01 2004 Yehuda Ben-Yosef <ilar@altlinux.ru> 0.2.8-alt1
- 0.2.8

* Fri Dec 12 2003 Yehuda Ben-Yosef <ilar@altlinux.ru> 0.2.5-alt2
- building without *.la

* Wed Nov 05 2003 Yehuda Ben-Yosef <ilar@altlinux.ru> 0.2.5-alt1
- 0.2.5
- new buildrequires and rebuilding in hasher

* Mon Feb 03 2003 Yehuda Ben-Yosef <ilar@altlinux.ru> 0.2.4-alt1
- 0.2.4

* Thu Oct 31 2002 Rider <rider@altlinux.ru> 0.2.2-alt1
- first build for ALT

* Wed Oct 09 2002 Thierry Vignaud <tvignaud@mandrakesoft.com> 0.2.2-1mdk
- new release

* Mon Jun 24 2002 Thierry Vignaud <tvignaud@mandrakesoft.com> 0.2.1-1mdk
- new release
- moves translations to zvbi package

* Wed Jun 05 2002 Stefan van der Eijk <stefan@eijk.nu> 0.1.1-2mdk
- BuildRequires

* Thu Apr 18 2002 Thierry Vignaud <tvignaud@mandrakesoft.com> 0.1.1-1mdk
- initial release
