%define abiversion 26.5

Name: ecl
Version: 26.5.5
Release: alt1
Summary: Embeddable Common-Lisp

License: LGPL-2.1-or-later and BSD-2-Clause and MIT and ALT-Public-Domain and GFDL-1.3-no-invariants-or-later
Group: Development/Other
URL:     https://common-lisp.net/project/ecl/
# VCS: https://gitlab.com/embeddable-common-lisp/ecl.git
# Source-url: https://gitlab.com/embeddable-common-lisp/ecl/-/archive/%version/ecl-%version.tar.gz
Source: %name-%version.tar
Source1: %name.desktop
# A modified version of src/util/ecl.svg with extra whitespace removed.  The
# extra whitespace made the icon appear very small and shoved into a corner.
Source3: %name.pc.in
Source2: %name.svg
# Do not use a separate thread to handle signals by default if built with
# boehm-gc support.
# This prevents a deadlock when building maxima with ecl support in
# fedora, and should handle by default these problems:
# http://trac.sagemath.org/sage_trac/ticket/11752
# http://www.mail-archive.com/ecls-list@lists.sourceforge.net/msg00644.html
Patch2: %name-26.5.5-signal-handling-thread.patch
# GCC does not implement support for #pragma STDC FENV_ACCESS
Patch3: %name-20.4.24-fenv-access.patch
# Avoid an infinite loop if there is a write error on stderr.  See
# build/pkgs/ecl/patches/write_error.patch in the sagemath distribution.
Patch4: %name-26.5.5-write-error.patch
# Fix bogus test compromised by LTO.
Patch5: %name-20.4.24-configure.patch
# Fix generated manual subdirectory
Patch6: %name-21.2.1-alt-doc-build.patch

BuildRequires: gcc-c++
BuildRequires: desktop-file-utils
BuildRequires: docbook5-schemas
BuildRequires: docbook5-style-xsl
BuildRequires: emacs-common
BuildRequires: libgmp-devel
BuildRequires: libgmpxx-devel
BuildRequires: makeinfo
BuildRequires: perl(FileHandle.pm)
BuildRequires: perl(IPC/Open2.pm)
BuildRequires: pkgconfig(atomic_ops)
BuildRequires: pkgconfig(bdw-gc)
BuildRequires: pkgconfig(libffi)
BuildRequires: pkgconfig(x11)
BuildRequires: texinfo
BuildRequires: texlive
BuildRequires: xmlto

Source44: import.info

# The native Lisp compiler always needs the public headers and linker files.
Requires: lib%name-devel = %EVR

%description
ECL (Embeddable Common Lisp) is an implementation of the Common Lisp
language as defined by the ANSI X3J13 specification.  ECL features a
bytecode compiler and interpreter, the ability to build standalone
executables and libraries, and extensions such as ASDF, sockets, and
Gray streams.

%package -n lib%name%abiversion
Summary: Embeddable Common Lisp shared library
Group: System/Libraries

%description -n lib%name%abiversion
Shared library for applications embedding the ECL Common Lisp implementation.

%package -n lib%name-devel
Summary: Development files for Embeddable Common Lisp
Group: Development/Lisp
Requires: lib%name%abiversion = %EVR

%description -n lib%name-devel
Headers, linker files and build metadata for embedding ECL.

%prep
%setup
%patch2 -p1
%patch3 -p0
%patch4 -p1
%patch5 -p0
%patch6 -p1
# Remove spurious executable bits
find src/{c,h} -type f -perm /0111 -exec chmod a-x {} \+


%build
%global optflags_lto %optflags_lto -ffat-lto-objects
%add_optflags -std=gnu17
%configure --enable-manual=html \
    --enable-gmp=system --enable-boehm=system --enable-libatomic=system --with-dffi=system --disable-rpath --with-sse=auto \
    CFLAGS="%optflags -Wno-unused -Wno-return-type -Wno-unknown-pragmas"

# Parallel build does NOT work.  Do NOT use _smp_mflags.
make MAKEINFO=makeinfo

%install
%makeinstall_std

install -d %buildroot%_pkgconfigdir
sed -e 's|@PREFIX@|%_prefix|' \
    -e 's|@LIBDIR@|%_libdir|' \
    -e 's|@INCLUDEDIR@|%_includedir|' \
    -e 's|@VERSION@|%version|' \
    -e "s|@LIBS@|$(%buildroot%_bindir/ecl-config --libs)|" \
    -e "s|@CFLAGS@|$(%buildroot%_bindir/ecl-config --cflags)|" \
    %SOURCE3 > %buildroot%_pkgconfigdir/ecl.pc

# Remove installed files that are in the wrong place
rm -fr %buildroot%_docdir
rm -f %buildroot%_libdir/Copyright
rm -f %buildroot%_libdir/LGPL

# Install the man pages
mkdir -p %buildroot%_man1dir
sed -e "s|@bindir@|%_bindir|" src/doc/ecl.man.in > \
  %buildroot%_man1dir/ecl.1
cp -p src/doc/ecl-config.man.in %buildroot%_man1dir/ecl-config.1

# Add missing executable bits
chmod a+x %buildroot%_libdir/ecl-%version/dpp
chmod a+x %buildroot%_libdir/ecl-%version/ecl_min

# Install the desktop file
desktop-file-install --dir=%buildroot%_desktopdir %SOURCE1

# Install the desktop icon
mkdir -p %buildroot%_iconsdir/hicolor/scalable/apps
cp -p %SOURCE2 %buildroot%_iconsdir/hicolor/scalable/apps

%files
%doc examples CHANGELOG README.md build/doc/manual/html
%doc src/doc/amop.txt src/doc/types-and-classes
%_bindir/ecl
%_desktopdir/ecl.desktop
%_iconsdir/hicolor/scalable/apps/ecl.svg
%_libdir/ecl*
%_man1dir/ecl.1*

%files -n lib%name%abiversion
%doc LICENSE
%_libdir/libecl.so.%abiversion
%_libdir/libecl.so.%version

%files -n lib%name-devel
%_bindir/ecl-config
%_includedir/ecl
%_libdir/libecl.so
%_libdir/libecl.so.26
%_pkgconfigdir/ecl.pc
%_man1dir/ecl-config.1*

%changelog
* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 26.5.5-alt1
- NMU: new version 26.5.5.
- Use system GMP, Boehm GC, libatomic-ops and libffi.
- Provide pkg-config metadata for native compilation and embedding.
- Split libecl26.5 and libecl-devel; retain the compiler development files.
- Clarify LGPL-2.1-or-later and manual GFDL licensing.
- Refresh inherited runtime workarounds and drop obsolete compiler fixes.

* Wed Jun 03 2026 Andrey Cherepanov <cas@altlinux.org> 21.2.1-alt2
- FTBFS: built with -std=gnu17.

* Fri Oct 13 2023 Andrey Cherepanov <cas@altlinux.org> 21.2.1-alt1.1
- FTBFS: used emacs-common without version.
- Fixed documentation build.

* Fri Aug 27 2021 Andrey Cherepanov <cas@altlinux.org> 21.2.1-alt1
- New version.

* Fri Aug 27 2021 Andrey Cherepanov <cas@altlinux.org> 20.4.24-alt4
- FTBFS: add -ffat-lto-objects to %%optflags_lto.
- Spec cleanup.

* Mon Jun 21 2021 Andrey Cherepanov <cas@altlinux.org> 20.4.24-alt3
- Inital build in Sisyphus.

* Wed Jan 27 2021 Igor Vlasenko <viy@altlinux.ru> 20.4.24-alt2_3
- update to new release by fcimport

* Wed Nov 04 2020 Igor Vlasenko <viy@altlinux.ru> 20.4.24-alt1_3
- update

* Thu Mar 05 2020 Igor Vlasenko <viy@altlinux.ru> 16.1.3-alt1_11
- update to new release by fcimport

* Tue Aug 06 2019 Igor Vlasenko <viy@altlinux.ru> 16.1.3-alt1_10
- update to new release by fcimport

* Fri Mar 01 2019 Igor Vlasenko <viy@altlinux.ru> 16.1.3-alt1_8
- update to new release by fcimport

* Fri Jan 25 2019 Igor Vlasenko <viy@altlinux.ru> 16.1.3-alt1_7
- update to new release by fcimport

* Wed Aug 01 2018 Igor Vlasenko <viy@altlinux.ru> 16.1.3-alt1_6
- update to new release by fcimport

* Wed Apr 04 2018 Igor Vlasenko <viy@altlinux.ru> 16.1.3-alt1_5
- update to new release by fcimport

* Wed Sep 27 2017 Igor Vlasenko <viy@altlinux.ru> 16.1.3-alt1_3
- update to new release by fcimport

* Wed Mar 15 2017 Igor Vlasenko <viy@altlinux.ru> 16.1.3-alt1_1
- update to new release by fcimport

* Sun May 29 2016 Igor Vlasenko <viy@altlinux.ru> 16.1.2-alt1_1
- update to new release by fcimport

* Wed Mar 02 2016 Igor Vlasenko <viy@altlinux.ru> 16.0.0-alt1_2
- update to new release by fcimport

* Wed Apr 08 2015 Igor Vlasenko <viy@altlinux.ru> 13.5.1-alt1_9
- update to new release by fcimport

* Wed Sep 10 2014 Igor Vlasenko <viy@altlinux.ru> 13.5.1-alt1_7
- update to new release by fcimport

* Mon Jul 07 2014 Igor Vlasenko <viy@altlinux.ru> 13.5.1-alt1_6
- update to new release by fcimport

* Thu Aug 22 2013 Igor Vlasenko <viy@altlinux.ru> 13.5.1-alt1_3
- update to new release by fcimport

* Wed Jul 24 2013 Igor Vlasenko <viy@altlinux.ru> 13.5.1-alt1_2
- update to new release by fcimport

* Sat May 04 2013 Igor Vlasenko <viy@altlinux.ru> 12.12.1-alt1_4
- update to new release by fcimport

* Thu Dec 20 2012 Igor Vlasenko <viy@altlinux.ru> 12.12.1-alt1_2
- fc import

