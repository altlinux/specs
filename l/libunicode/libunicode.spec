%define _unpackaged_files_terminate_build 1

%def_with check

Name: libunicode
Version: 0.10.0
Release: alt1

Summary: Modern C++20 Unicode library
License: Apache-2.0
Group: System/Libraries
Url: https://github.com/contour-terminal/libunicode

Source: %name-%version.tar

# wget -c ftp://ftp.unicode.org/Public/18.0.0/idna/{IdnaMappingTable,IdnaTestV2}.txt
Source1: IdnaMappingTable.txt
Source2: IdnaTestV2.txt

BuildRequires(pre): rpm-macros-cmake

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: unicode-ucd

%if_with check
BuildRequires: ctest
BuildRequires: catch-devel
%endif

%description
The goal of libunicode library is to bring painless unicode support to C++
with simple and easy to understand APIs. The API naming conventions are
chosen to look familiar to those using the C++ standard libary.

%package devel
Summary: Development files for %name
Group: Development/C++
Requires: %name = %{version}-%{release}

%description devel
The %{name}-devel package contains development files for %{name}.

%package tools
Summary: Tools for %name
Group: Text tools
Requires: %name = %{version}-%{release}

%description tools
The %{name}-tools package contains tools about %name.

%prep
%setup
mkdir _ucd
cp -v %SOURCE1 %SOURCE2 _ucd/

%build
%cmake \
       -Wno-author \
       -DLIBUNICODE_TOOLS=ON \
       -DLIBUNICODE_UCD_DIR=%_datadir/unicode/ucd \
       -DLIBUNICODE_IDNA_DIR=_ucd \
       -DLIBUNICODE_IDNA_MAPPING_TABLE_SHA256=a03b1eb38032268c696406a83f0972d6a815acd2c8d4151d42ec0fda70ffced1 \
       -DLIBUNICODE_IDNA_TEST_SHA256=0236b75c5b20dfd857b3b5cf75509887959d6ab00d6c7bda9b7dc3df518c1fde \
       -DLIBUNICODE_UCD_VERSION=%(rpm -q --qf '%%{version}' unicode-ucd) \
%if_with check
       -DLIBUNICODE_TESTING=ON
%else
       -DLIBUNICODE_TESTING=OFF
%endif
%cmake_build

%install
%cmake_install

%check
%ctest

%files
%doc LICENSE README.md
%_libdir/libunicode*.so.0*

%files devel
%dir %_includedir/libunicode/
%_includedir/libunicode/*
%dir %_libdir/cmake/libunicode/
%_libdir/cmake/libunicode/*
%_libdir/libunicode*.so

%files tools
%_bindir/unicode-query

%changelog
* Wed Dec 23 2026 Nikolay Strelkov <snk@altlinux.org> 0.10.0-alt1
- New version 0.10.0.

* Thu Nov 05 2026 Nikolay Strelkov <snk@altlinux.org> 0.9.5-alt1
- New version 0.9.5.

* Sun Nov 01 2026 Nikolay Strelkov <snk@altlinux.org> 0.9.4-alt2
- Spec refined.

* Wed Oct 14 2026 Nikolay Strelkov <snk@altlinux.org> 0.9.4-alt1
- New version 0.9.4.

* Mon Aug 24 2026 Nikolay Strelkov <snk@altlinux.org> 0.9.3-alt1
- Initial build for Sisyphus
