%define _unpackaged_files_terminate_build 1
%define soname 5

Name: libyang
Version: 6.5.2
Release: alt1
Summary: YANG data modeling language library
Url: https://github.com/CESNET/libyang
Source: %name-%version.tar
License: BSD-3-Clause
Group: System/Libraries

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: pkgconfig(libpcre2-8) >= 10.21

%description
Libyang is YANG data modeling language parser and toolkit
written (and providing API) in C.

%package -n %name%soname
Summary: YANG data modeling language library
Group: System/Libraries

%description -n %name%soname
Libyang is YANG data modeling language parser and toolkit
written (and providing API) in C.

%package devel
Summary: Development files for libyang
Group: Development/C
Requires: %name%soname = %EVR
Requires: pkgconfig(libpcre2-8) >= 10.21

%description devel
Headers of libyang library.

%package modules
Summary: YANG modules for libyang
Group: System/Libraries
Conflicts: %name < %version
BuildArch: noarch

%description modules
YANG modules for libyang.

%package tools
Summary: YANG validator tools
Group: Other
Requires: %name%soname = %EVR

%description tools
YANG validator tools.

%prep
%setup

%build
%cmake -DCMAKE_BUILD_TYPE=RelWithDebInfo
%cmake_build

%install
%cmake_install
mkdir -p %buildroot%_datadir/yang

%files -n %name%soname
%_libdir/*.so.%{soname}*

%files modules
%_datadir/yang

%files tools
%_bindir/*
%_man1dir/yang*

%files devel
%_libdir/*.so
%_libdir/cmake/*
%_pkgconfigdir/*.pc
%_includedir/%name

%changelog
* Thu Dec 17 2026 Pavel Shilov <zerospirit@altlinux.org> 6.5.2-alt1
- updated from 6.4.13 to 6.5.2

* Fri Nov 27 2026 Pavel Shilov <zerospirit@altlinux.org> 6.4.13-alt1
- updated from 5.8.6 to 6.4.13

* Wed Jul 08 2026 Pavel Shilov <zerospirit@altlinux.org> 5.8.6-alt1
- New version 5.8.6.

* Mon Apr 06 2026 Pavel Shilov <zerospirit@altlinux.org> 5.4.9-alt1
- New version 5.4.9.

* Fri Feb 27 2026 Pavel Shilov <zerospirit@altlinux.org> 4.2.2-alt1
- New version 4.2.2.

* Thu Feb 26 2026 Pavel Shilov <zerospirit@altlinux.org> 3.13.6-alt1
- New version 3.13.6.

* Wed Aug 20 2025 Pavel Shilov <zerospirit@altlinux.org> 3.13.5-alt1
- New version 3.13.5.

* Fri Jul 04 2025 Pavel Shilov <zerospirit@altlinux.org> 3.12.2-alt1
- New version 3.12.2.

* Thu May 02 2024 Alexey Shabalin <shaba@altlinux.org> 2.1.148-alt1
- New version 2.1.148.

* Wed May 03 2023 Alexey Shabalin <shaba@altlinux.org> 2.1.55-alt1
- New version 2.1.55.

* Sun Jan 22 2023 Alexey Shabalin <shaba@altlinux.org> 2.1.30-alt1
- new version 2.1.30

* Mon Oct 10 2022 Alexey Shabalin <shaba@altlinux.org> 2.0.231-alt1
- new version 2.0.231

* Fri Jun 03 2022 Alexey Shabalin <shaba@altlinux.org> 2.0.194-alt1
- new version 2.0.194

* Mon Mar 21 2022 Alexey Shabalin <shaba@altlinux.org> 2.0.164-alt1
- new version 2.0.164

* Mon Feb 21 2022 Alexey Shabalin <shaba@altlinux.org> 2.0.112-alt1
- Initial build.

