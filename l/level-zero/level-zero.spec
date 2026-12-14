%define soversion 1
Name: level-zero
Version: 1.37.0
Release: alt1

Summary: OneAPI Level Zero Specification Headers and Loader
License: MIT
Group: Development/C

Url: https://github.com/oneapi-src/level-zero
VCS:https://github.com/oneapi-src/level-zero.git
Source: %name-%version.tar

ExclusiveArch: x86_64

BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: opencl-headers
BuildRequires: libspdlog-devel

%description
The objective of the oneAPI Level-Zero Application Programming Interface
(API) is to provide direct-to-metal interfaces to offload accelerator
devices. Its programming interface can be tailored to any device needs
and can be adapted to support broader set of languages features such as
function pointers, virtual functions, unified memory,
and I/O capabilities.

%package -n libze%soversion
Summary: This package contains the shared libraries for Level Zero
Group: Development/C
Conflicts: liboneapi-level-zero1 = %EVR
Obsoletes: liboneapi-level-zero1 = %EVR

%description -n libze%soversion
This package contains the shared libraries for Level Zero.

%package -n libze-devel
Summary: The oneAPI Level Zero Specification Headers and Loader development package
Group: Development/C
Requires: libze%soversion = %EVR
Provides: oneapi-level-zero-devel = %EVR

%description -n libze-devel
The libze-devel package contains library and header files for
developing applications that use libze.

%prep
%setup

%build
%cmake -DSYSTEM_SPDLOG=ON
%cmake_build

%install
%cmake_install

%files -n libze%soversion
%doc LICENSE
%doc README.md SECURITY.md
%_libdir/libze_loader.so.%soversion.*
%_libdir/libze_loader.so.%soversion
%_libdir/libze_validation_layer.so.%soversion.*
%_libdir/libze_validation_layer.so.%soversion
%_libdir/libze_tracing_layer.so.%soversion.*
%_libdir/libze_tracing_layer.so.%soversion

%files -n libze-devel
%_includedir/level_zero
%_libdir/libze_loader.so
%_libdir/libze_validation_layer.so
%_libdir/libze_tracing_layer.so
%_pkgconfigdir/libze_loader.pc
%_pkgconfigdir/level-zero.pc

%changelog
* Mon Dec 14 2026 Anton Farygin <rider@altlinux.org> 1.37.0-alt1
- 1.34.0 -> 1.37.0

* Tue Sep 29 2026 Artem Krasovskiy <aibure@altlinux.org> 1.34.0-alt1
- 1.32.0 -> 1.34.0

* Tue Jul 21 2026 Anton Farygin <rider@altlinux.org> 1.32.0-alt1
- 1.28.6 -> 1.32.0

* Tue May 19 2026 Anton Farygin <rider@altlinux.org> 1.28.6-alt1
- 1.28.4 -> 1.28.6

* Wed Apr 22 2026 Anton Farygin <rider@altlinux.org> 1.28.4-alt1
- 1.28.0 -> 1.28.4 (Closes: #58817)

* Wed Mar 18 2026 L.A. Kostis <lakostis@altlinux.ru> 1.28.0-alt1
- 1.28.0.

* Sun Mar 15 2026 L.A. Kostis <lakostis@altlinux.ru> 1.27.0-alt1
- 1.27.0.

* Mon Oct 13 2025 Andrey Kovalev <ded@altlinux.org> 1.24.3-alt1
- new version 1.24.3

* Tue Sep 23 2025 Andrey Kovalev <ded@altlinux.org> 1.24.2-alt1
- new version 1.24.2

* Thu Aug 28 2025 L.A. Kostis <lakostis@altlinux.ru> 1.23.2-alt1
- new version 1.23.2.

* Thu Jul 03 2025 Andrey Kovalev <ded@altlinux.org> 1.23.0-alt1
- new version 1.23.0

* Tue May 20 2025 Andrey Kovalev <ded@altlinux.org> 1.22.2-alt1
- new version 1.22.2

* Thu Apr 10 2025 Andrey Kovalev <ded@altlinux.org> 1.21.8-alt1
- new version 1.21.8

* Tue Mar 11 2025 Andrey Kovalev <ded@altlinux.org> 1.21.1-alt1
- new version 1.21.1

* Mon Jan 20 2025 Andrey Kovalev <ded@altlinux.org> 1.20.2-alt1
- new version 1.20.2

* Fri Dec 13 2024 Andrey Kovalev <ded@altlinux.org> 1.19.2-alt1
- new version 1.19.2
- built according to shared libs policy

* Sat Aug 17 2024 Boris Yumankulov <boria138@altlinux.org> 1.17.28-alt1
- new version 1.17.28

* Wed Jul 31 2024 Boris Yumankulov <boria138@altlinux.org> 1.17.19-alt1
- initial build for ALT Sisyphus

