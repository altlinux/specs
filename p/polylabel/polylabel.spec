%define _unpackaged_files_terminate_build 1

%def_with check

Name: polylabel
Version: 2.1.0
Release: alt1

Summary: A fast algorithm for finding the pole of inaccessibility of a polygon
License: ISC
Group: Development/C++
URL: https://github.com/mapnik/polylabel
VCS: https://github.com/mapnik/polylabel

Source: %name-%version.tar
Patch: %name-%version-%release.patch

%if_with check
BuildRequires: gcc-c++
BuildRequires: mapbox-geometry-devel
%endif

%description
A fast algorithm for finding polygon pole of inaccessibility,
the most distant internal point from the polygon outline
(not to be confused with centroid).
Useful for optimal placement of a text label on a polygon.

%package devel
Summary: %summary
Group: Development/C++
BuildArch: noarch
Requires: mapbox-geometry-devel

%description devel
A fast algorithm for finding polygon pole of inaccessibility,
the most distant internal point from the polygon outline
(not to be confused with centroid).
Useful for optimal placement of a text label on a polygon.

%prep
%setup
%autopatch -p1

%build
%if_with check
%__cxx %optflags -Iinclude test/test.cpp -o run_tests
%endif

%install
install -d %buildroot%_includedir
cp -a include/mapbox %buildroot%_includedir

%check
./run_tests

%files devel
%doc LICENSE README.md
%_includedir/mapbox/%name.hpp

%changelog
* Thu Dec 03 2026 Valery Zabrovsky <brow@altlinux.org> 2.1.0-alt1
- Initial build for ALT Sisyphus.
