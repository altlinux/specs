%define _unpackaged_files_terminate_build 1
%define sover 0

%def_with check

Name: libefivardecode
Version: 0.1.0
Release: alt1

Summary: Library to decode EFI variables
License: LGPL-2.1-or-later
Group: System/Libraries
Url: https://github.com/birdie-github/libefivardecode

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: pkgconfig(jansson)

%if_with check
BuildRequires: ctest
%endif

%description
A read-only UEFI variable decoder with a C ABI. A caller supplies
an original variable name, namespace GUID, attributes and payload
from memory. An installed JSON registry describes variable meanings.
The decoder returns an owned tree with numeric values, strings,
byte ranges, provenance and diagnostics. The CLI also reads Linux
efivarfs directories, including offline copies.

%package -n %name%sover
Summary: Sample library specfile
Group: System/Libraries

%description -n %name%sover
A read-only UEFI variable decoder with a C ABI. A caller supplies
an original variable name, namespace GUID, attributes and payload
from memory. An installed JSON registry describes variable meanings.
The decoder returns an owned tree with numeric values, strings,
byte ranges, provenance and diagnostics.

%package -n efivardecode
Summary: CLI tool to decode EFI variables
Group: System/Kernel and hardware
Requires: %name%sover = %EVR

%description -n efivardecode
CLI tool to decode EFI variables, based on %name.

%package devel
Summary: Library to decode EFI variables (development files)
Group: Development/C++
Requires: %name%sover = %EVR

%description devel
Development files for %name.

%prep
%setup

%build
%cmake
%cmake_build

%install
%cmake_install

%check
%ctest

%files -n efivardecode
%doc LICENSE README.md
%_bindir/efivardecode

%files -n %name%sover
%_libdir/libefivardecode.so.%sover
%_libdir/libefivardecode.so.%sover.*
%dir %_datadir/libefivardecode
%dir %_datadir/libefivardecode/registry.d
%_datadir/libefivardecode/registry.d/*.json

%files devel
%_includedir/efivardecode.h
%_libdir/libefivardecode.so
%_pkgconfigdir/libefivardecode.pc

%changelog
* Sun Dec 20 2026 Nikolay Strelkov <snk@altlinux.org> 0.1.0-alt1
- Initial build for Sisyphus
