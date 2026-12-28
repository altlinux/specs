%def_disable snapshot
%define _libexecdir %_prefix/libexec
%define pkgtestsdir %_libexecdir/lutok/tests
%define pkgdocdir %_defaultdocdir/%name-%version
%define sover 4

%def_enable atf
%def_with doxygen
%def_disable check

Name: lutok
Version: 0.7.2
Release: alt1

Summary: Lightweight C++ API library for Lua
License: BSD-3-Clause
Group: Development/Tools
Url: https://github.com/jmmv/lutok

Vcs: https://github.com/jmmv/lutok.git

%if_disabled snapshot
Source: https://github.com/jmmv/%name/archive/%name-%version/%name-%version.tar.gz
%else
Source: %name-%version.tar
%endif
Patch1: %name-0.6.3-alt-testdir.patch

%define lua_ver 5.4
Requires: lua%lua_ver

BuildRequires: gcc-c++
%{?_enable_atf:BuildRequires: libatf-c++-devel >= 0.21 libatf-sh-devel}
BuildRequires: liblua%lua_ver-devel >= %lua_ver
%{?_with_doxygen:BuildRequires: doxygen graphviz}
%{?_enable_check:BuildRequires: kyua}

%description
Lutok provides thin C++ wrappers around the Lua C API to ease the
interaction between C++ and Lua. These wrappers make intensive use of
RAII to prevent resource leakage, expose C++-friendly data types, report
errors by means of exceptions and ensure that the Lua stack is always
left untouched in the face of errors. The library also provides a small
subset of miscellaneous utility functions built on top of the wrappers.

Lutok focuses on providing a clean and safe C++ interface; the drawback
is that it is not suitable for performance-critical environments.  In
order to implement error-safe C++ wrappers on top of a Lua C binary
library, Lutok adds several layers or abstraction and error checking
that go against the original spirit of the Lua C API and thus degrade
performance.

%package -n lib%name
Summary: Shared Lutok library
Group: System/Libraries

%description -n lib%name
Lutok provides thin C++ wrappers around the Lua C API to ease the
interaction between C++ and Lua. These wrappers make intensive use of
RAII to prevent resource leakage, expose C++-friendly data types, report
errors by means of exceptions and ensure that the Lua stack is always
left untouched in the face of errors. The library also provides a small
subset of miscellaneous utility functions built on top of the wrappers.

Lutok focuses on providing a clean and safe C++ interface; the drawback
is that it is not suitable for performance-critical environments.  In
order to implement error-safe C++ wrappers on top of a Lua C binary
library, Lutok adds several layers or abstraction and error checking
that go against the original spirit of the Lua C API and thus degrade
performance.

%package -n lib%name-devel
Summary: Libraries and header files for Lutok development
Group: Development/C++
Requires: lib%name = %EVR

%description -n lib%name-devel
Provides the libraries and header files to develop applications that
use the Lutok C++ API to Lua.

%package -n lib%name-devel-doc
Summary: API documentation of the Lutok library and example programs
Group: Development/Documentation
BuildArch: noarch
Conflicts: lib%name < %version

%description -n lib%name-devel-doc
Provides HTML documentation describing the API of the Lutok library
and a collection of sample source programs to demonstrate the use
of the library.

%package tests
Summary: Run-time tests of the Lutok library
Group: Development/Tools
Requires: lib%name = %EVR

%description tests
This package installs the run-time tests for the Lutok library.
To run this tests use the following command:
$ kyua test -k %pkgtestsdir/Kyuafile

%prep
%setup %{?_disable_snapshot:-n %name-%name-%version}
%patch1 -b .test

%build
%autoreconf
%configure \
    --disable-static \
    %{subst_with doxygen} \
    %{subst_enable atf} \
    --docdir=%pkgdocdir \
    --htmldir=%pkgdocdir/html
%nil
%make_build

%install
%makeinstall_std

%check
%make -k check VERBOSE=1

%files -n lib%name
%_libdir/lib%name.so.%{sover}*
%doc README* NEWS*

%files -n lib%name-devel
%_includedir/%name
%_libdir/lib%name.so
%_pkgconfigdir/%name.pc

%files -n lib%name-devel-doc
%pkgdocdir/

%if_enabled atf
%files tests
%pkgtestsdir/
%endif

%changelog
* Mon Dec 28 2026 Yuri N. Sedunov <aris@altlinux.org> 0.7.2-alt1
- 0.7.2

* Thu Dec 03 2026 Yuri N. Sedunov <aris@altlinux.org> 0.7.1-alt1
- 0.7.1

* Tue Sep 29 2026 Yuri N. Sedunov <aris@altlinux.org> 0.6.3-alt1
- 0.6.3

* Sun Dec 28 2025 Yuri N. Sedunov <aris@altlinux.org> 0.6.2-alt1
- 0.6.2

* Fri Jan 03 2025 Yuri N. Sedunov <aris@altlinux.org> 0.6-alt1
- 0.6 (ported to lua-5.4)
- enabled %%check

* Wed Aug 17 2022 Yuri N. Sedunov <aris@altlinux.org> 0.4-alt1
- first build for Sisyphus (0.4-15-g8f8eaef)


