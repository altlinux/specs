%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}
%define soname 8

Name: libffi
Version: 3.8.3
Release: alt1
Epoch: 1

Summary: Foreign Function Interface library
License: MIT
Group: System/Libraries
URL: https://sourceware.org/libffi/
VCS: https://github.com/libffi/libffi
Source: %name-%version.tar
Patch: %name-%version-%release.patch

%{?!_without_check:%{?!_disable_check:BuildRequires: dejagnu, gcc-c++, /proc, /dev/pts}}

BuildRequires: makeinfo

%description
The libffi library provides a portable, high level programming
interface to various calling conventions.  This allows a programmer
to call any function specified by a call interface description
at run time.

%package -n libffi%soname
Summary: Header files and library for Foreign Function Interface development
Group: System/Libraries
Provides: libffi = %epoch:%version-%release

%description -n libffi%soname
The libffi library provides a portable, high level programming
interface to various calling conventions.  This allows a programmer
to call any function specified by a call interface description
at run time.

This package contains Foreign Function Interface shared library
which is needed to run Foreign Function Interface dynamically
linked programs.

%package devel
Summary: Header files and library for Foreign Function Interface development
Group: Development/Other
Requires: libffi%soname = %epoch:%version-%release

%description devel
The libffi library provides a portable, high level programming
interface to various calling conventions.  This allows a programmer
to call any function specified by a call interface description
at run time.

This package includes the header files and library needed for
Foreign Function Interface development.

%package devel-static
Summary: Static library for Foreign Function Interface development
Group: Development/Other
Requires: libffi-devel = %epoch:%version-%release

%description devel-static
The libffi library provides a portable, high level programming
interface to various calling conventions.  This allows a programmer
to call any function specified by a call interface description
at run time.

This package includes the static library needed for
Foreign Function Interface development.

%prep
%setup
%patch -p1

%build
%autoreconf
%configure --enable-exec-static-tramp
%make_build

%check
[ -w /dev/ptmx -a -f /proc/self/maps ] || exit
make -k check

%install
%makeinstall_std

%files -n %name%soname
%_libdir/*.so.%soname
%_libdir/*.so.%soname.*

%files devel
%doc README.md
%_includedir/*
%_libdir/*.so
%_pkgconfigdir/*
%_man3dir/*
%_infodir/*

%files devel-static
%_libdir/*.a

%changelog
* Mon Dec 28 2026 Anton Farygin <rider@altlinux.org> 1:3.8.3-alt1
- 3.8.2 -> 3.8.3

* Sat Nov 28 2026 Anton Farygin <rider@altlinux.org> 1:3.8.2-alt1
- 3.8.0 -> 3.8.2

* Thu Sep 17 2026 Anton Farygin <rider@altlinux.org> 1:3.8.0-alt1
- 3.7.1 -> 3.8.0

* Tue Jul 28 2026 Anton Farygin <rider@altlinux.org> 1:3.7.1-alt1
- 3.5.2 -> 3.7.1
- re-enabled exec static trampolines

* Tue Sep 09 2025 Anton Farygin <rider@altlinux.com> 1:3.5.2-alt1
- 3.5.1 -> 3.5.2

* Wed Jul 23 2025 Anton Farygin <rider@altlinux.com> 1:3.5.1-alt1
- 3.4.0 -> 3.5.1

* Tue May 13 2025 Anton Farygin <rider@altlinux.com> 1:3.4.8-alt1
- 3.4.7 -> 3.4.8

* Mon Feb 24 2025 Anton Farygin <rider@altlinux.ru> 1:3.4.7-alt1
- 3.4.6 -> 3.4.7

* Sun Feb 25 2024 Anton Farygin <rider@altlinux.ru> 1:3.4.6-alt1
- 3.4.6

* Wed Oct 05 2022 Anton Farygin <rider@altlinux.ru> 1:3.4.3-alt1
- 3.4.3

* Tue Oct 19 2021 Anton Farygin <rider@altlinux.ru> 1:3.4.2-alt2
- Built with disable-exec-static-tramp for a workaround for
  upstream incompatability with gjs, gobject-introspection and other projects
  that use ffi_closure_alloc as a way to allocate executable memory.
  (libffi PR #647)

* Sat Oct 16 2021 Anton Farygin <rider@altlinux.ru> 1:3.4.2-alt1
- 3.4.2

* Tue May 19 2020 Gleb F-Malinovskiy <glebfm@altlinux.org> 1:3.3-alt1
- Updated to v3.3.

* Tue May 19 2020 Gleb F-Malinovskiy <glebfm@altlinux.org> 1:3.2.1-alt3
- Fixed testsuite regressions.
- Fixed License tag.

* Sat Jun 09 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 1:3.2.1-alt2
- Applied patch for aarch64 from Fedora.

* Mon Jan 25 2016 Gleb F-Malinovskiy <glebfm@altlinux.org> 1:3.2.1-alt1
- Updated to 3.2.1.

* Wed Aug 27 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 1:3.1-alt2
- Fix pkgconfig.
- Apply patch libffi-3.1-fix-exec-stack from fedora.

* Fri Aug 22 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 1:3.1-alt1
- New version.

* Mon Sep 19 2011 Alexey Tourbin <at@altlinux.ru> 1:3.0.10-alt1
- Updated to 3.0.10.

* Wed Mar 09 2011 Dmitry V. Levin <ldv@altlinux.org> 1:3.0.9-alt5
- Rebuilt for debuginfo.

* Thu Oct 28 2010 Kirill A. Shutemov <kas@altlinux.org> 1:3.0.9-alt4
- Rebuilt for soname set-versions.

* Fri Aug 20 2010 Dmitry V. Levin <ldv@altlinux.org> 1:3.0.9-alt3
- Fixed exported header files for -m32.

* Fri Aug 20 2010 Dmitry V. Levin <ldv@altlinux.org> 1:3.0.9-alt2
- Relocated header files to standard location.
- Dropped libffiX.Y provides/obsoletes.

* Sat Jul 31 2010 Kirill A. Shutemov <kas@altlinux.org> 1:3.0.9-alt1
- Initial build of standalone libffi for ALT Linux (closes: #20672)
