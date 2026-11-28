%define abiversion 24

Name: flint
Version: 3.6.0
Release: alt1

Summary: Fast Library for Number Theory

License: LGPL-3.0-or-later
Group: System/Libraries
URL: https://flintlib.org/
# Source-url: https://github.com/flintlib/flint/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Patch0: flint-mpfr-internals-optional.patch

BuildRequires: libgmp-devel >= 6.2.1
BuildRequires: libmpfr-devel >= 4.1.0
BuildRequires: libcblas-devel python3

%description
FLINT is a C library for number theory, polynomial arithmetic, exact
linear algebra, and real and complex ball arithmetic.

%package -n lib%name%abiversion
Summary: Fast arithmetic and number theory library
Group: System/Libraries

%description -n lib%name%abiversion
FLINT provides fast arithmetic for integers, polynomials, matrices,
and real and complex balls.

%package -n lib%name-devel
Summary: Development files for FLINT
Group: Development/C
Requires: lib%name%abiversion = %EVR
Conflicts: libflint2-devel

%description -n lib%name-devel
Headers and development files for the FLINT arithmetic library.

%prep
%setup
%patch0 -p1

%build
./bootstrap.sh
%configure --disable-static --with-blas --disable-avx2 --disable-avx512
%make_build

%check
%make_build check MOD="fmpz fmpz_poly nmod_mat arb acb"

%install
%makeinstall_std
# Verify the actual built SONAME before creating the ABI package.
readelf -d %buildroot%_libdir/libflint.so.%abiversion | grep -F 'Library soname: [libflint.so.%abiversion]'
rm -f %buildroot%_libdir/libflint.la

%files -n lib%name%abiversion
%doc README.md
%_libdir/libflint.so.%abiversion
%_libdir/libflint.so.%abiversion.*

%files -n lib%name-devel
%_includedir/flint/
%_libdir/libflint.so
%_pkgconfigdir/flint.pc

%changelog
* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 3.6.0-alt1
- New version 3.6.0.
- Introduce the current FLINT library alongside the legacy FLINT2 package.
- Support MPFR builds without exported private high-product functions.
- Added BuildRequires: libcblas-devel, python3.
- Removed BuildRequires: cmake, gcc-c++, libblas-devel, libgc-devel.
- Removed BuildRequires: texlive-collection-basic.

* Mon Apr 24 2023 Leontiy Volodin <lvol@altlinux.org> 2.9.0-alt1
- New version (2.9.0).

* Tue Apr 26 2022 Leontiy Volodin <lvol@altlinux.org> 2.8.5-alt1
- New version (2.8.5).

* Fri Nov 19 2021 Leontiy Volodin <lvol@altlinux.org> 2.8.4-alt1
- New version (2.8.4).

* Fri Nov 05 2021 Leontiy Volodin <lvol@altlinux.org> 2.8.3-alt1
- New version (2.8.3).

* Tue Oct 19 2021 Leontiy Volodin <lvol@altlinux.org> 2.8.2-alt1
- New version (2.8.2).

* Sat Oct 02 2021 Leontiy Volodin <lvol@altlinux.org> 2.8.1-alt1
- New version (2.8.1).

* Wed Sep 29 2021 Leontiy Volodin <lvol@altlinux.org> 2.8.0-alt1
- Initial build for ALT Sisyphus (thanks fedora for the spec).
- Built as require for libpynac.
