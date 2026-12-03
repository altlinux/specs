%define _unpackaged_files_terminate_build 1

%def_with check

Name: mapbox-geometry
Version: 2.0.3
Release: alt1

Summary: C++ geometry types
License: ISC
Group: Development/C++
URL: https://github.com/mapbox/geometry.hpp
VCS: https://github.com/mapbox/geometry.hpp

Source: %name-%version.tar
# Catch 1.9.0 header from mapbox-variant patched for glibc 2.34+
Source1: catch.hpp

Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake
%if_with check
BuildRequires: rpm-build-cmake
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: mapbox-variant-devel
%endif

%description
Provides header-only, generic C++ interfaces for geometry types,
geometry collections, and features.

These types are designed to be easy to parse and serialize to GeoJSON.
They should also be a robust and high performance container
for data processing and conversion.

%package devel
Summary: %summary
Group: Development/C++
BuildArch: noarch
Requires: mapbox-variant-devel
Provides: %name = %EVR

%description devel
Provides header-only, generic C++ interfaces for geometry
types, geometry collections, and features.

These types are designed to be easy to parse and serialize
to GeoJSON and to be a robust and high performance container
for data processing and conversion.

%prep
%setup
%autopatch -p1
cp -a %SOURCE1 include

%build
%if_with check
%cmake \
    -DBENCHMARKS=OFF
%cmake_build
%endif

%install
install -d %buildroot%_includedir
cp -a include/mapbox %buildroot%_includedir

%check
%_cmake__builddir/unit-tests

%files devel
%doc LICENSE README.md
%_includedir/mapbox/*

%changelog
* Tue Dec 01 2026 Valery Zabrovsky <brow@altlinux.org> 2.0.3-alt1
- Initial build for ALT Sisyphus.
