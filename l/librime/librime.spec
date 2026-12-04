%define soversion 1
Name: librime
Version: 1.18.0
Release: alt1
License: GPL-3.0-only
Summary: Rime Input Method Engine Library
Group: Development/C
Url: https://rime.im/
VCS: https://github.com/rime/librime/
Source0: %name-%version.tar
Patch0: %name-%version-alt-system-spdlog.patch

BuildRequires: gcc-c++
BuildRequires(pre): rpm-macros-cmake
BuildRequires: ctest cmake, opencc-devel
BuildRequires: boost-complete >= 1.46
BuildRequires: zlib-devel
BuildRequires: libglog-devel, libgtest-devel
BuildRequires: libyaml-cpp-devel
BuildRequires: libgflags-devel
BuildRequires: libmarisa-devel
BuildRequires: libleveldb-devel
BuildRequires: libspdlog-devel

%description
Rime Input Method Engine Library

Support for shape-based and phonetic-based input methods,
including those for Chinese dialects.

A selected dictionary in Traditional Chinese,
powered by opencc for Simplified Chinese output.

%package -n librime%soversion
Summary: Shared library for the %name library
Group: System/Libraries

%description -n librime%soversion
Rime Input Method Engine Library

Support for shape-based and phonetic-based input methods,
including those for Chinese dialects.

A selected dictionary in Traditional Chinese,
powered by opencc for Simplified Chinese output.

This package contains the shared library.

%package devel
Group: Development/C
Summary: Development files for %name
Requires: librime%soversion = %EVR

%description devel
The %name-devel package contains libraries and header files for
developing applications that use %name.

%package tools
Group: Development/C
Summary: Tools for %name
Requires: librime1 = %EVR

%description tools
The %name-tools package contains tools for %name.

%prep
%setup
%patch0 -p1

%build
%cmake -DCMAKE_BUILD_TYPE=Release -DCMAKE_POLICY_DEFAULT_CMP0167=NEW
%cmake_build

%install
%cmake_install

%files -n librime%soversion
%doc README.md LICENSE
%_libdir/librime.so.%soversion
%_libdir/librime.so.%soversion.*

%files devel
%_includedir/*
%_libdir/*.so
%_libdir/pkgconfig/rime.pc
%dir %_datadir/cmake/rime
%_datadir/cmake/rime/RimeConfig.cmake

%files tools
%_bindir/rime_deployer
%_bindir/rime_dict_manager
%_bindir/rime_patch
%_bindir/rime_table_decompiler

%changelog
* Thu Dec 03 2026 Anton Farygin <rider@altlinux.org> 1.18.0-alt1
- 1.17.0 -> 1.18.0

* Wed Aug 05 2026 Anton Farygin <rider@altlinux.org> 1.17.0-alt1
- 1.16.1 -> 1.17.0

* Thu Jan 22 2026 Anton Farygin <rider@altlinux.org> 1.16.1-alt1
- 1.16.0 -> 1.16.1

* Sun Jan 11 2026 Anton Farygin <rider@altlinux.org> 1.16.0-alt1
- 1.15.0 -> 1.16.0

* Thu Nov 27 2025 Anton Farygin <rider@altlinux.com> 1.15.0-alt1
- 1.13.1 -> 1.15.0

* Mon Feb 24 2025 Anton Farygin <rider@altlinux.ru> 1.13.1-alt1
- 1.11.2 -> 1.13.1

* Mon Aug 26 2024 Anton Farygin <rider@altlinux.ru> 1.11.2-alt1
- 1.11.2

* Tue Oct 10 2023 Igor Vlasenko <viy@altlinux.org> 1.9.0-alt1_1
- update to new release by fcimport

* Tue Aug 29 2023 Igor Vlasenko <viy@altlinux.org> 1.8.5-alt1_3
- update to new release by fcimport

* Thu Apr 20 2023 Igor Vlasenko <viy@altlinux.org> 1.8.5-alt1_1
- update to new release by fcimport

* Sat Feb 25 2023 Igor Vlasenko <viy@altlinux.org> 1.8.4-alt1_2
- update to new release by fcimport

* Wed Sep 28 2022 Igor Vlasenko <viy@altlinux.org> 1.7.3-alt1_2
- new version

