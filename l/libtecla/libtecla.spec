%define _unpackaged_files_terminate_build 1
%{?optflags_lto:%global optflags_lto %nil}

%define sover 1

Name: libtecla
Version: 1.6.3
Release: alt1

Summary: Interactive command line editing facilities
License: X11
Group: Development/C
URL: https://www.astro.caltech.edu/~mcs/tecla

# Source-url: https://www.astro.caltech.edu/~mcs/tecla/libtecla-%version.tar.gz
Source: %name-%version.tar

# from openSUSE
Patch1: libtecla-add-destdir.patch
Patch2: libtecla-makefiles-rules-no-rpath.patch
Patch3: libtecla-cppflags.patch
Patch4: libtecla-only-reentrant.patch

BuildRequires: libncursesw-devel

%description
The tecla library provides UNIX and LINUX programs with interactive
command line editing facilities, similar to those of the UNIX tcsh shell.
In addition to simple command-line editing, it supports recall of previously
entered command lines, TAB completion of file names or other tokens,
and in-line wild-card expansion of filenames. The internal functions
which perform file-name completion and wild-card expansion are also available
externally for optional use by programs.

%package -n %name%sover
Summary: Command-line editing library
Group: System/Libraries

%description -n %name%sover
The tecla library provides UNIX and LINUX programs with interactive
command line editing facilities, similar to those of the UNIX tcsh shell.
In addition to simple command-line editing, it supports recall of previously
entered command lines, TAB completion of file names or other tokens,
and in-line wild-card expansion of filenames. The internal functions
which perform file-name completion and wild-card expansion are also available
externally for optional use by programs.

%package devel
Summary: Development files for %name
Group: Development/C
Requires: %name%sover = %EVR

%description devel
%summary.

%package devel-static
Summary: Files for static linkage against %name
Group: Development/C
Requires: %name-devel = %EVR

%description devel-static
%summary.

%package tools
Summary: %summary
Group: Other

%description tools
%summary.

%package doc
Summary: Documentation for %name
Group: Documentation
BuildArch: noarch

%description doc
%summary.

%prep
%setup
%autopatch -p1

%build
%autoreconf
%configure CPPFLAGS=-Wno-cpp
%make_build

%install
%makeinstall_std

# packaging reentrant stuff only; make non-reentrant things point to it
ln -s libtecla_r.so %buildroot%_libdir/libtecla.so
ln -s libtecla_r.a %buildroot%_libdir/libtecla.a
ln -s enhance_r %buildroot%_bindir/enhance

%files -n %name%sover
%_libdir/%{name}_r.so.%sover
%_libdir/%{name}_r.so.%version

%files devel
%doc README RELEASE.NOTES PORTING
%_libdir/%name.so
%_libdir/%{name}_r.so
%_includedir/%name.h
%_man3dir/*.3.*
%_man5dir/*.5.*
%_man7dir/*.7.*

%files devel-static
%_libdir/%name.a
%_libdir/%{name}_r.a

%files tools
%_bindir/enhance
%_bindir/enhance_r
%_man1dir/*.1.*

%files doc
%doc html/*

%changelog
* Tue Dec 29 2026 Valery Zabrovsky <brow@altlinux.org> 1.6.3-alt1
- Initial build for ALT Sisyphus.
