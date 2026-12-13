%def_disable static
%define optflags_lto %nil
%define git 0b9b49c

Name: libbacktrace
Version: 1.0
Release: alt0.6.g%{git}
Summary: C++ embedded library to produce symbolic backtraces
License: BSD
Group: Development/C
URL: https://github.com/ianlancetaylor/libbacktrace
Source: %name.tar

Patch: libbacktrace-alt-debuginfo.patch

BuildRequires: gcc zlib-devel liblzma-devel libzstd-devel

%description
%name - A C library that may be linked into a C/C++ program to produce symbolic
backtraces.

The libbacktrace library may be linked into a program or library and used to
produce symbolic backtraces. Sample uses would be to print a detailed backtrace
when an error occurs or to gather detailed profiling information. In general
the functions provided by this library are async-signal-safe, meaning that they
may be safely called from a signal handler.


%package devel
Summary: Headers for library of %name
Group: Development/C
Requires: %name%{?_disable_shared:-devel-static} = %EVR

%description devel
Headers for library of %name


%if_enabled static
%package devel-static
Summary: Static library of %name
Group: Development/C
Requires: %name-devel = %EVR

%description devel-static
Static library of %name.
%endif


%prep
%setup -n %name
%patch -p1

%build
%autoreconf
%configure --enable-shared
%make_build

%install
mkdir -p %buildroot{%_includedir,%_libdir}
install -p -m644 {backtrace.h,backtrace-supported.h} %buildroot%_includedir/
cp -a .libs/*.so* %buildroot%_libdir/
%if_enabled static
install -p -m644 .libs/*.a %buildroot%_libdir/
%endif

%check
make check

%files
%_libdir/*.so.*

%files devel
%doc README.md LICENSE
%_includedir/*
%_libdir/*.so

%if_enabled static
%files devel-static
%_libdir/*.a
%endif

%changelog
* Sun Dec 13 2026 L.A. Kostis <lakostis@altlinux.ru> 1.0-alt0.6.g0b9b49c
- Updated to GIT 0b9b49c.
- tests: fix debuginfo tests.

* Wed Mar 26 2025 L.A. Kostis <lakostis@altlinux.ru> 1.0-alt0.5.gfa7f019
- Updated to GIT fa7f019.

* Wed Dec 18 2024 L.A. Kostis <lakostis@altlinux.ru> 1.0-alt0.4.g943f958
- Updated to GIT 943f958.
- Enable tests.

* Fri Jul 07 2023 L.A. Kostis <lakostis@altlinux.ru> 1.0-alt0.3.gcdb64b6
- Updated to GIT cdb64b6.
- Include backtrace-supported.h (closes #46699).

* Mon Jan 23 2023 L.A. Kostis <lakostis@altlinux.ru> 1.0-alt0.2.gad106d5
- Updated to GIT ad106d5.
- Enable zstd support.

* Tue Jun 08 2021 L.A. Kostis <lakostis@altlinux.ru> 1.0-alt0.1.gd0f5e95
- Initial build for ALTLinux.
