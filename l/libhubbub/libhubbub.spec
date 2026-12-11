%define soname 0
%define oname hubbub
%define netsurf %_datadir/netsurf-buildsystem

Name: libhubbub
Version: 0.3.8
Release: alt1

Summary: Hubbub is an HTML5 compliant parsing library, written in C
License: MIT
Group: System/Libraries

Url: https://www.netsurf-browser.org/projects/hubbub/

# https://download.netsurf-browser.org/libs/releases/
Source: %name-%version.tar

BuildRequires: gcc-c++
BuildRequires: gperf
BuildRequires: netsurf-buildsystem
BuildRequires: libparserutils-devel
BuildRequires: libjson-c-devel

%description
Hubbub is an HTML5 compliant parsing library, written in C.
It was developed as part of the NetSurf project and is available
for use by other software under the MIT licence.

The HTML5 specification defines a parsing algorithm, based on the
behaviour of mainstream browsers, which provides instructions for
how to parse all markup, both valid and invalid. As a result, Hubbub
parses web content well.

If you are looking for an HTML5 parser in Python or Ruby, you may wish
to look at html5lib.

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
* Fri Dec 11 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.3.8-alt1
- Initial build for ALT Linux.

