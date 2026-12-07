%define soname 13

Name: primesieve
Version: 13.0
Release: alt1
Summary: A prime number generator
License: BSD-2-Clause
Group: Sciences/Mathematics
Url: https://github.com/kimwalisch/primesieve
VCS: https://github.com/kimwalisch/primesieve

# Source-url: https://github.com/kimwalisch/primesieve/archive/v%version.tar.gz#/%name-%version.tar.gz
Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildPreReq: rpm-build-ninja ctest
BuildRequires: gcc-c++ cmake >= 3.9 doxygen texlive asciidoc-a2x graphviz

%description
primesieve is a command-line program that generates primes using the
sieve of Eratosthenes algorithm. It can generate primes and prime
k-tuplets (twin primes, prime triplets, ...) up to 2^64 and find the
nth prime.

%package -n lib%name%soname
Summary: C/C++ library for generating prime numbers
Group: System/Libraries

%description -n lib%name%soname
This package contains the shared runtime library for primesieve.

%package -n lib%name-devel
Summary: Development files for the primesieve library
Group: Development/Other

%description -n lib%name-devel
This package contains the C/C++ header files and the configuration
files for developing applications that use the primesieve library.
It also contains the API documentation of the library.

%prep
%setup
%patch -p1

%build
%cmake \
    -GNinja \
    -DPRIMESIEVE_VERSION=%version \
    -DBUILD_STATIC_LIBS=OFF \
    -DBUILD_DOC=ON \
    -DBUILD_MANPAGE=ON \
    -DBUILD_TESTS=ON \
    -DCMAKE_SKIP_RPATH:BOOL=OFF
cmake --build "%_cmake__builddir" -j%__nprocs

%install
%cmake_install

%check
cd %_cmake__builddir
ctest

%files
%doc README.md ChangeLog
%_bindir/primesieve
%_man1dir/primesieve.1*

%files -n lib%name%soname
%doc COPYING
%_libdir/libprimesieve.so.%soname
%_libdir/libprimesieve.so.%{version}*

%files -n lib%name-devel
%doc examples
%_libdir/libprimesieve.so
%_includedir/primesieve.h
%_includedir/primesieve.hpp
%dir %_includedir/primesieve
%_includedir/primesieve/StorePrimes.hpp
%_includedir/primesieve/iterator.h
%_includedir/primesieve/iterator.hpp
%_includedir/primesieve/primesieve_error.hpp
%dir %_libdir/cmake/primesieve
%_libdir/cmake/primesieve/*.cmake
%_pkgconfigdir/primesieve.pc

%changelog
* Mon Dec 07 2026 Leontiy Volodin <lvol@altlinux.org> 13.0-alt1
- New version 13.0.

* Mon Nov 16 2026 Leontiy Volodin <lvol@altlinux.org> 12.18-alt1
- New version 12.18.

* Mon Nov 09 2026 Leontiy Volodin <lvol@altlinux.org> 12.17-alt1
- New version 12.17.

* Wed Sep 30 2026 Leontiy Volodin <lvol@altlinux.org> 12.16-alt1
- New version 12.16.

* Mon Jul 20 2026 Leontiy Volodin <lvol@altlinux.org> 12.15-alt1
- New version 12.15.

* Tue May 12 2026 Leontiy Volodin <lvol@altlinux.org> 12.14-alt1
- New version 12.14.

* Mon Feb 09 2026 Leontiy Volodin <lvol@altlinux.org> 12.13-alt1
- New version 12.13.

* Tue Jan 27 2026 Leontiy Volodin <lvol@altlinux.org> 12.12-alt1
- New version 12.12.

* Tue Dec 16 2025 Leontiy Volodin <lvol@altlinux.org> 12.11-alt1
- New version 12.11.

* Thu Nov 06 2025 Leontiy Volodin <lvol@altlinux.org> 12.10-alt1
- New version 12.10.

* Mon May 26 2025 Leontiy Volodin <lvol@altlinux.org> 12.9-alt1
- New version 12.9.

* Tue Apr 15 2025 Leontiy Volodin <lvol@altlinux.org> 12.8-alt1
- New version 12.8.

* Mon Mar 03 2025 Leontiy Volodin <lvol@altlinux.org> 12.7-alt1
- New version 12.7.

* Tue Nov 19 2024 Leontiy Volodin <lvol@altlinux.org> 12.6-alt1
- New version 12.6.
- Added vcs tag.

* Tue Oct 29 2024 Leontiy Volodin <lvol@altlinux.org> 12.5-alt1
- New version 12.5.

* Tue Aug 06 2024 Leontiy Volodin <lvol@altlinux.org> 12.4-alt1
- New version 12.4.

* Fri Apr 19 2024 Leontiy Volodin <lvol@altlinux.org> 12.3-alt1
- New version 12.3.

* Mon Mar 11 2024 Leontiy Volodin <lvol@altlinux.org> 12.1-alt1
- New version 12.1.

* Tue Feb 27 2024 Leontiy Volodin <lvol@altlinux.org> 12.0-alt1
- New version 12.0.

* Thu Jan 11 2024 Leontiy Volodin <lvol@altlinux.org> 11.2-alt1
- New version 11.2.

* Mon May 29 2023 Leontiy Volodin <lvol@altlinux.org> 11.1-alt1
- New version 11.1.

* Fri Dec 09 2022 Leontiy Volodin <lvol@altlinux.org> 11.0-alt1
- New version (11.0).

* Mon Jul 11 2022 Leontiy Volodin <lvol@altlinux.org> 8.0-alt1
- New version (8.0).

* Wed May 04 2022 Leontiy Volodin <lvol@altlinux.org> 7.9-alt1
- New version (7.9).

* Thu Mar 10 2022 Leontiy Volodin <lvol@altlinux.org> 7.8-alt1
- New version (7.8).

* Wed Dec 08 2021 Leontiy Volodin <lvol@altlinux.org> 7.7-alt1
- New version (7.7).

* Fri Nov 26 2021 Leontiy Volodin <lvol@altlinux.org> 7.6-alt1
- Initial build for ALT Sisyphus (thanks opensuse for the spec).
- Built as require for sagemath.
