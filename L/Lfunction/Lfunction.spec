%define soname 2

Name: Lfunction
Version: 2.2.2
Release: alt1

Summary: C++ L-function command line interface

License: GPL-2.0+
Group: Sciences/Mathematics
URL: https://gitlab.com/sagemath/lcalc
VCS: https://gitlab.com/sagemath/lcalc

# Source-url: https://gitlab.com/sagemath/lcalc/-/archive/%version/lcalc-%version.tar.bz2
Source: lcalc-%version.tar
Patch: lcalc-%version-%release.patch
Patch1: lcalc-i586-test-accuracy.patch

Provides: L-function = %version-%release

BuildRequires: gcc-c++
BuildRequires: libgmp-devel
BuildRequires: libpari-devel
BuildRequires: libmpfr-devel
BuildRequires: gengetopt

%description
C++ L-function command line interface.

%package -n lib%name%soname
Summary: C++ L-function class library
Group: System/Libraries

%description -n lib%name%soname
C++ L-function class library.

%package -n lib%name-devel
Summary: Development libraries/headers for %name
Group: Development/Other

%description -n lib%name-devel
Headers and libraries for development with %name.

%prep
%setup -n lcalc-%version
%if "%(rpmquery --qf '%%{VERSION}' libtool)" < "2.5.4"
%patch -p1
%endif
%patch1 -p1
# gengetopt 2.23
sed -i '1i\#include <iostream>' \
  src/lcalc/Lcommandline.cc

%build
%autoreconf
%configure --with-pari

# Get rid of undesirable hardcoded rpaths.
sed -e 's|^hardcode_libdir_flag_spec=.*|hardcode_libdir_flag_spec=""|g' \
    -e 's|^runpath_var=LD_RUN_PATH|runpath_var=DIE_RPATH_DIE|g' \
    -i libtool

%make_build

%check
LD_LIBRARY_PATH="$PWD/src/libLfunction/.libs" %make_build check

%install
%makeinstall_std

rm %buildroot%_libdir/libLfunction.la
# We select the files we want in doc
rm -fr %buildroot%_docdir/lcalc

%files
%doc doc/{ChangeLog,CONTRIBUTORS,COPYING} README.md
%_bindir/lcalc
%_man1dir/lcalc.1*

%files -n lib%name%soname
%_libdir/libLfunction.so.%{soname}*

%files -n lib%name-devel
%doc doc/examples
%_includedir/lcalc/
%_libdir/libLfunction.so
%_pkgconfigdir/lcalc.pc

%changelog
* Thu Dec 03 2026 Leontiy Volodin <lvol@altlinux.org> 2.2.2-alt1
- New version 2.2.2.

* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 2.1.1-alt2.1
- NMU: rebuild with libpari-devel for the new PARI ABI.
- Backport upstream PARI 2.19 compatibility fixes.
- Adjust the double-precision test tolerance on i586.

* Fri Jun 19 2026 Leontiy Volodin <lvol@altlinux.org> 2.1.1-alt2
- Fixed build on gengetopt 2.23.

* Thu Jul 31 2025 Leontiy Volodin <lvol@altlinux.org> 2.1.1-alt1
- New version 2.1.1.

* Mon Feb 03 2025 Leontiy Volodin <lvol@altlinux.org> 2.1.0-alt1
- New version 2.1.0.
- Added vcs tag.

* Thu Mar 02 2023 Leontiy Volodin <lvol@altlinux.org> 2.0.5-alt1
- New version.
- Updated url and source links.

* Wed Oct 27 2021 Leontiy Volodin <lvol@altlinux.org> 1.23-alt1
- Initial build for ALT Sisyphus (thanks fedora for the spec).
- Built as require for sagemath.
