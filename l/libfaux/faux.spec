%define _unpackaged_files_terminate_build 1
%define sover 2

Name: libfaux
Version: 2.2.1
Release: alt2

Summary: A library with a set of auxiliary functions

Group: Development/C
License: BSD-like
Url: https://src.libcode.org/pkun/faux
Vcs: https://src.libcode.org/pkun/faux

Packager: Paul Wolneykien <manowar@altlinux.org>

Source0: %name-%version.tar
Patch0: faux-sys-exit-err-failed-pidfile.patch
Patch100: %name-%version-alt.patch

%description
The library contains a set of auxiliary functions.
These functions are:

* Base I/O and memory functions
* String functions
* Text to integer conversion functions
* System DBs related functions
* List implementation
* Working with INI files
* Working with file line-by-line
* Etc.

%package -n %name%sover
Group: Development/C
License: BSD-like
Summary: A library with a set of auxiliary functions

%description -n %name%sover
The library contains a set of auxiliary functions.
These functions are:

* Base I/O and memory functions
* String functions
* Text to integer conversion functions
* System DBs related functions
* List implementation
* Working with INI files
* Working with file line-by-line
* Etc.

%package devel
Group: Development/C
License: BSD-like
Summary: A library with a set of auxiliary functions

%description devel
The library contains a set of auxiliary functions.
This package contains the development files for the library.

%prep
%setup
%autopatch -p1

%build
%autoreconf
%configure --disable-static
%make_build

%install
%makeinstall_std

%files -n %name%sover
%doc README.md
%_libdir/%name.so.%sover
%_libdir/%name.so.%sover.*
%_bindir/faux-file2c
%_bindir/faux-getch
%exclude %_bindir/testc

%files devel
%dir %_includedir/faux
%_includedir/faux/*.h
%_libdir/%name.so

%changelog
* Wed Dec 09 2026 Paul Wolneykien <manowar@altlinux.org> 2.2.1-alt2
- Fix: Make faux_daemon() handle the errors (patch).

* Tue Dec 08 2026 Paul Wolneykien <manowar@altlinux.org> 2.2.1-alt1
- Initial build for Sisyphus.
