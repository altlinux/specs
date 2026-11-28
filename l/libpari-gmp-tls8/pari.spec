%define sover 8
%define lname libpari-gmp-tls%sover

%define oname pari

Name: libpari-gmp-tls8
Version: 2.15.5
Release: alt2

Summary: PARI library for legacy ABI 8 applications

License: GPL-2.0-only
Group: System/Legacy libraries
Url: https://pari.math.u-bordeaux.fr/
#Git-Clone:	https://pari.math.u-bordeaux.fr/git/pari.git
#Git-Web:	https://pari.math.u-bordeaux.fr/cgi-bin/gitweb.cgi

Source: %oname-%version.tar

BuildRequires: libfltk-devel
BuildRequires: libgmp-devel
BuildRequires: libX11-devel
BuildRequires: libreadline-devel
BuildRequires: xorg-proto-devel
BuildRequires: texlive texlive-dist

Provides: libpari-gmp = %version

%description
Legacy PARI shared library for applications requiring ABI 8.

%package gp
Summary: Frontend to the PARI Computer Algebra System
Group: Sciences/Mathematics

%description gp
PARI/GP is a computer algebra system designed for fast computations
in number theory (factorizations, algebraic number theory, elliptic
curves), but also contains a large number of other useful functions
to compute with mathematical entities such as matrices, polynomials,
power series, algebraic numbers etc., and a lot of transcendental
functions.

%package devel
Summary: Development files for the PARI CAS
Group: Development/Other
Requires: %lname = %version

%description devel
PARI/GP is a computer algebra system designed for fast computations
in number theory (factorizations, algebraic number theory, elliptic
curves), but also contains a large number of other useful functions
to compute with mathematical entities such as matrices, polynomials,
power series, algebraic numbers etc., and a lot of transcendental
functions.

%prep
%setup -n %oname-%version
# Get rid of undesirable hardcoded rpaths.
sed -i "s|runpathprefix='.*'|runpathprefix=''|" \
  config/get_ld

%build
./Configure --prefix="%prefix" \
  --bindir="%_bindir" --includedir="%_includedir" \
  --libdir="%_libdir" \
  --sysdatadir="%_libdir" --datadir="%_datadir/%oname" \
  --mt=pthread
%make_build all \
  CFLAGS="%optflags -fno-strict-aliasing" \
  STRIP=true

%install
%makeinstall_std
rm -rf %buildroot%_bindir %buildroot%_includedir %buildroot%_datadir
rm -f %buildroot%_libdir/libpari.so %buildroot%_libdir/pari.cfg

%files
%doc COPYING
%_libdir/libpari-gmp-tls.so.%version
%_libdir/libpari-gmp-tls.so.%sover

%changelog
* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 2.15.5-alt2
- Package the legacy PARI ABI 8 library.

* Wed Mar 20 2024 Ivan A. Melnikov <iv@altlinux.org> 2.15.5-alt1.1
- NMU: adjust man pages symlinks (fixes FTBFS on loongarch64)

* Tue Feb 27 2024 Leontiy Volodin <lvol@altlinux.org> 2.15.5-alt1
- New version 2.15.5.

* Tue Jul 11 2023 Leontiy Volodin <lvol@altlinux.org> 2.15.4-alt1
- New version 2.15.4.

* Wed Mar 15 2023 Leontiy Volodin <lvol@altlinux.org> 2.15.3-alt1
- New version (2.15.3).

* Tue Jan 03 2023 Leontiy Volodin <lvol@altlinux.org> 2.15.2-alt1
- New version (2.15.2).

* Mon Nov 07 2022 Leontiy Volodin <lvol@altlinux.org> 2.15.1-alt1
- New version (2.15.1).

* Tue Oct 25 2022 Leontiy Volodin <lvol@altlinux.org> 2.15.0-alt1
- New version (2.15.0).

* Thu Apr 07 2022 Leontiy Volodin <lvol@altlinux.org> 2.13.4-alt1
- New version (2.13.4) with rpmgs script.

* Tue Oct 26 2021 Leontiy Volodin <lvol@altlinux.org> 2.13.3-alt1
- New version (2.13.3) with rpmgs script.

* Fri Jul 02 2021 Leontiy Volodin <lvol@altlinux.org> 2.13.2-alt1
- New version (2.13.2) with rpmgs script.

* Fri Jun 11 2021 Leontiy Volodin <lvol@altlinux.org> 2.13.1-alt1
- Initial build for ALT Sisyphus (thanks opensuse for the spec).
