%define soname 0
%define oname dom
%define netsurf %_datadir/netsurf-buildsystem

Name: libdom
Version: 0.4.2
Release: alt1

Summary: LibDOM is an implementation of the W3C DOM, written in C
License: MIT
Group: System/Libraries

Url: https://www.netsurf-browser.org/projects/libdom/

# https://download.netsurf-browser.org/libs/releases/
Source: %name-%version.tar

Patch: gcc14-fix-calloc-transposed-args.patch

BuildRequires: gcc-c++
BuildRequires: netsurf-buildsystem
BuildRequires: pkgconfig(libhubbub)
BuildRequires: libwapcaplet-devel
BuildRequires: libexpat-devel
BuildRequires: perl-libxml-perl
BuildRequires: perl-Switch
BuildRequires: perl-XML-XPath

%description
LibDOM is an implementation of the W3C DOM, written in C.
It is currently in development for use with NetSurf and is
intended to be suitable for use in other projects too.

%package devel
Summary: Development files for %name
Group: Development/C
%description devel
The %name-devel package contains libraries and header files for
developing applications that use %name.

%package -n %name%soname
Group: System/Libraries
Summary: %name library
%description -n %name%soname
%name library.

%prep
%setup
%patch -p1

%build
%install
install -d %buildroot
make install PREFIX=%buildroot NSSHARED=%netsurf COMPONENT_TYPE=lib-shared INCLUDEDIR=%_includedir LIBDIR=%_libdir
#fixed prefix in .pc file
subst 's|%buildroot|/usr|' %buildroot%_libdir/pkgconfig/%name.pc
sed -i 's/\/\/usr\//\//g' %buildroot%_libdir/pkgconfig/%name.pc

%check
%make_build NSSHARED=%netsurf test

%files devel
%doc COPYING README
%_includedir/%oname
%_libdir/pkgconfig/%name.pc
%_libdir/%name.so

%files -n %name%soname
%_libdir/%name.so.%soname
%_libdir/%name.so.%{soname}.*

%changelog
* Fri Dec 11 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.4.2-alt1
- Initial build for ALT Linux.

