%define soname 1
%def_enable tests

Name: libgbinder

Version: 1.1.56
Release: alt0.1
Summary: Binder client library
License: BSD
Group: System/Libraries
Url: https://github.com/mer-hybris/libgbinder
Source: %name-%version.tar

%define libglibutil_version 1.0.83

BuildRequires: pkgconfig(glib-2.0) >= 2.32
BuildRequires: pkgconfig(libglibutil) >= %libglibutil_version
BuildRequires: pkgconfig
BuildRequires: bison
BuildRequires: flex
%if_enabled tests
BuildRequires: pkgconfig(gio-2.0) pkgconfig(gio-unix-2.0)
%endif

%description
C interfaces for Android binder

%package -n %{name}%{soname}
Summary: Binder client library
Group: System/Libraries

%description -n %{name}%{soname}
C interfaces for Android binder

%package devel
Summary: Development library for %name
Group: Development/C

%description devel
This package contains the development library for %name.

# Tools
%package tools
Summary: Binder tools
Group: System/Configuration/Other

%description tools
Binder command line utilities

%prep
%setup

%build
make %_smp_mflags CFLAGS="%optflags" LIBDIR=%_libdir KEEP_SYMBOLS=1 release pkgconfig
make -C tools/binder-bridge KEEP_SYMBOLS=1 release
make -C tools/binder-list KEEP_SYMBOLS=1 release
make -C tools/binder-ping KEEP_SYMBOLS=1 release
make -C tools/binder-call KEEP_SYMBOLS=1 release

%install
make LIBDIR=%_libdir DESTDIR=%buildroot install-dev
make -C tools/binder-bridge DESTDIR=%buildroot install
make -C tools/binder-list DESTDIR=%buildroot install
make -C tools/binder-ping DESTDIR=%buildroot install
make -C tools/binder-call DESTDIR=%buildroot install

%if_enabled tests
%check
make -C unit test
%endif

%files -n %{name}%{soname}
%_libdir/%name.so.*
%doc LICENSE README AUTHORS

%files devel
%dir %_includedir/gbinder
%_libdir/pkgconfig/*.pc
%_libdir/%name.so
%_includedir/gbinder/*.h

%files tools
%_bindir/binder-bridge
%_bindir/binder-list
%_bindir/binder-ping
%_bindir/binder-call

%changelog
* Sun Dec 13 2026 L.A. Kostis <lakostis@altlinux.ru> 1.1.56-alt0.1
- 1.1.56.

* Fri Jul 31 2026 L.A. Kostis <lakostis@altlinux.ru> 1.1.52-alt0.1
- 1.1.52.

* Mon Mar 09 2026 L.A. Kostis <lakostis@altlinux.ru> 1.1.44-alt0.1
- 1.1.44.

* Sun Sep 21 2025 L.A. Kostis <lakostis@altlinux.ru> 1.1.43-alt0.1
- 1.1.43.

* Fri Dec 20 2024 L.A. Kostis <lakostis@altlinux.ru> 1.1.42-alt0.1
- 1.1.42.

* Mon Dec 02 2024 L.A. Kostis <lakostis@altlinux.ru> 1.1.41-alt0.1
- 1.1.41.

* Thu Aug 15 2024 L.A. Kostis <lakostis@altlinux.ru> 1.1.40-alt0.1
- 1.1.40.

* Fri Mar 29 2024 L.A. Kostis <lakostis@altlinux.ru> 1.1.38-alt0.1
- 1.1.38.

* Mon Dec 18 2023 L.A. Kostis <lakostis@altlinux.ru> 1.1.35-alt0.1
- 1.0.35.

* Fri May 26 2023 L.A. Kostis <lakostis@altlinux.ru> 1.1.34-alt0.1
- 1.1.34.

* Thu Mar 30 2023 L.A. Kostis <lakostis@altlinux.ru> 1.1.33-alt0.1
- Initial build for ALTLinux.
