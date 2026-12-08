%define _unpackaged_files_terminate_build 1

%def_with check

Name: mapbox-wagyu
Version: 0.5.0
Release: alt1

Summary: A general library for geometry operations
# including parts of libpolyclipping used in the project
License: BSL-1.0
Group: Development/C++
URL: https://github.com/mapbox/wagyu
VCS: https://github.com/mapbox/wagyu

Source: %name-%version.tar
# gitmodules
Source1: tests_geometry-test-data.tar
# Catch 1.9.0 header from mapbox-variant patched for glibc 2.34+
Source2: catch.hpp

Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake
%if_with check
BuildRequires: rpm-build-cmake
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: mapbox-geometry-devel
BuildRequires: boost-devel-headers
BuildRequires: boost-filesystem-devel
BuildRequires: boost-geometry-devel
BuildRequires: rapidjson-devel
%endif

%description
Wagyu is a general library for basic geometric operations:
union; intersection; difference; XOR.
The output geometry from each of these operations is guaranteed
to be valid and simple as per the OGC.

%package devel
Summary: %summary
Group: Development/C++
BuildArch: noarch
Requires: mapbox-geometry-devel
Provides: %name = %EVR

%description devel
Wagyu is a general library for basic geometric operations:
union; intersection; difference; XOR.
The output geometry from each of these operations is guaranteed
to be valid and simple as per the OGC.

%prep
%setup -a1
%autopatch -p1
cp -a %SOURCE2 include

%build
%if_with check
%cmake
%cmake_build
%endif

%install
install -d %buildroot%_includedir
cp -a include/mapbox %buildroot%_includedir

%check
%_cmake__builddir/unit-tests
tests/run-geometry-tests.sh %_cmake__builddir/fixture-tests
# fuzzer runs infinitely until SIGINT or SIGTERM; let's fit in 10 sec
timeout --preserve-status -s INT 10s %_cmake__builddir/fuzzer-tests

%files devel
%doc LICENSE README.md CHANGELOG.md docs
%_includedir/mapbox/geometry/wagyu

%changelog
* Fri Dec 04 2026 Valery Zabrovsky <brow@altlinux.org> 0.5.0-alt1
- Initial build for ALT Sisyphus.
