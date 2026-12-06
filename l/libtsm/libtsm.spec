%define _unpackaged_files_terminate_build 1

Name: libtsm
Version: 4.8.1
Release: alt1
Summary: Terminal-emulator State Machine
Group: System/Libraries
License: MIT
URL: https://github.com/kmscon/libtsm
VCS: https://github.com/kmscon/libtsm.git
Source: %name-%version.tar
Patch: %name-%version-%release.patch
BuildRequires(pre): rpm-macros-meson
BuildRequires: meson
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(check)

%description
TSM is a state machine for DEC VT100-VT520 compatible terminal emulators.
It tries to support all common standards while keeping compatibility to
existing emulators like xterm, gnome-terminal, konsole...

TSM itself does not provide any rendering nor window management. It is a
simple plain state machine without any external dependencies. It can be
used to implement terminal emulators, but also to implement other applications
that need to interpret terminal escape sequences.

This library is very similar to libvte of the gnome project. However,
libvte is highly bound to GTK+, which makes it unsuitable for non-graphics
projects that need to parse escape sequences. Instead, TSM tries to restrict
its API to terminal emulation only. Furthermore, TSM does not try to
establish a new terminal emulation standard, but instead keeps compatibility
as close to xterm as possible. This is why the TERM variable can be set to
xterm-color256 with any TSM based terminal emulator.

%package devel
Summary: Development files for %name
Group: Development/C
Requires: %name = %EVR

%description devel
This package contains libraries and header files for
developing applications that use %name.

%prep
%setup
%autopatch -p1

%build
%meson
%meson_build

%install
%meson_install

%files
%doc COPYING README.md
%_libdir/*.so.*

%files devel
%_includedir/*
%_libdir/*.so
%_pkgconfigdir/*.pc

%changelog
* Sun Dec 06 2026 Anton Midyukov <antohami@altlinux.org> 4.8.1-alt1
- New version 4.8.1.

* Sun Sep 27 2026 Anton Midyukov <antohami@altlinux.org> 4.8.0-alt1
- New version 4.8.0.

* Fri Aug 21 2026 Anton Midyukov <antohami@altlinux.org> 4.7.1-alt1
- New version 4.7.1.

* Mon Aug 03 2026 Anton Midyukov <antohami@altlinux.org> 4.6.0-alt1
- New version 4.6.0.

* Tue Mar 03 2026 Alexey Shabalin <shaba@altlinux.org> 4.4.2-alt1
- updated from 4.3.0 to 4.4.2

* Thu Feb 19 2026 Alexey Shabalin <shaba@altlinux.org> 4.3.0-alt1
- updated from 4.2.0 to 4.3.0

* Thu Oct 16 2025 Alexey Shabalin <shaba@altlinux.org> 4.2.0-alt1
- New version 4.2.0.

* Fri Jul 25 2025 Alexey Shabalin <shaba@altlinux.org> 4.1.0-alt1
- New version 4.1.0.

* Thu Mar 24 2022 Alexey Shabalin <shaba@altlinux.org> 4.0.2-alt1
- new version 4.0.2

* Thu Aug 01 2019 Alexey Shabalin <shaba@altlinux.org> 4.0.1-alt1
- 4.0.1

* Tue Jun 17 2014 Alexey Shabalin <shaba@altlinux.ru> 3-alt1
- Initial Package.
