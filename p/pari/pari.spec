%define sover 10
%define lname libpari-gmp-tls%sover

Name: pari
Version: 2.19.1
Release: alt1

Summary: Computer Algebra System for computations in Number Theory

License: GPL-2.0-or-later
Group: Sciences/Mathematics
Url: https://pari.math.u-bordeaux.fr/
#Git-Clone:	https://pari.math.u-bordeaux.fr/git/pari.git
#Git-Web:	https://pari.math.u-bordeaux.fr/cgi-bin/gitweb.cgi

# Source-url: https://pari.math.u-bordeaux.fr/pub/pari/unix/pari-%version.tar.gz
Source: %name-%version.tar

BuildRequires: libfltk-devel
BuildRequires: libgmp-devel
BuildRequires: libX11-devel
BuildRequires: libreadline-devel
BuildRequires: xorg-proto-devel
BuildRequires: texlive texlive-dist

%description
PARI/GP is a computer algebra system designed for fast computations
in number theory (factorizations, algebraic number theory, elliptic
curves), but also contains a large number of other useful functions
to compute with mathematical entities such as matrices, polynomials,
power series, algebraic numbers etc., and a lot of transcendental
functions.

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

%package -n %lname
Summary: Computer Algebra System library for fast computations in Number Theory
# This is used by the data packages to avoid having a too-old version of libpari:
Group: System/Libraries
Provides: libpari-gmp = %version

%description -n %lname
PARI/GP is a computer algebra system designed for fast computations
in number theory (factorizations, algebraic number theory, elliptic
curves), but also contains a large number of other useful functions
to compute with mathematical entities such as matrices, polynomials,
power series, algebraic numbers etc., and a lot of transcendental
functions.

%package -n libpari-devel
Summary: Development files for the PARI CAS
Group: Development/Other
Requires: %lname = %EVR
Provides: pari-devel = %EVR
Obsoletes: pari-devel < %EVR

%description -n libpari-devel
PARI/GP is a computer algebra system designed for fast computations
in number theory (factorizations, algebraic number theory, elliptic
curves), but also contains a large number of other useful functions
to compute with mathematical entities such as matrices, polynomials,
power series, algebraic numbers etc., and a lot of transcendental
functions.

%prep
%setup
# Get rid of undesirable hardcoded rpaths.
sed -i "s|runpathprefix='.*'|runpathprefix=''|" \
  config/get_ld

%build
./Configure --prefix="%prefix" \
  --bindir="%_bindir" --includedir="%_includedir" \
  --libdir="%_libdir" \
  --sysdatadir="%_libdir" --datadir="%_datadir/%name" \
  --mt=pthread
%make_build all \
  CFLAGS="%optflags -fno-strict-aliasing" \
  STRIP=true

%install
%makeinstall_std
readelf -d %buildroot%_libdir/libpari-gmp-tls.so.* | grep SONAME

# workaround for https://bugzilla.altlinux.org/49749
for f in $(find "%buildroot%_mandir" -type l); do
  ln -srf "$(readlink -f "$f")" "$f"
done

%files gp
%_bindir/*
%_datadir/%name
%_libdir/%name.cfg
%_man1dir/*

%files -n %lname
%doc COPYING
%_libdir/libpari-gmp-tls.so.%version
%_libdir/libpari-gmp-tls.so.%sover

%files -n libpari-devel
%doc examples/
%doc CHANGES CHANGES-* NEW README
%_includedir/pari/
%_libdir/libpari.so

%changelog
* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 2.19.1-alt1
- NMU: new version 2.19.1.
- Package the new PARI shared-library ABI.
- Rename the development subpackage to libpari-devel.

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
