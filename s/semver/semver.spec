%define _unpackaged_files_terminate_build 1

%def_with check

Name: semver
Version: 1.0.1
Release: alt1

Summary: Semantic Versioning for modern C++
License: MIT
Group: Development/C++
URL: https://github.com/Neargye/semver
VCS: https://github.com/Neargye/semver

Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake
BuildRequires: cmake
BuildRequires: gcc-c++
%if_with check
BuildRequires: ctest
%endif

%description
Header-only C++17 library for Semantic Versioning 2.0.0.
Parse, validate, compare, format, and increment versions,
or match them against version ranges.  No dependencies.

%package devel
Summary: %summary
Group: Development/C++
BuildArch: noarch

%description devel
Header-only C++17 library for Semantic Versioning 2.0.0.
Parse, validate, compare, format, and increment versions,
or match them against version ranges.  No dependencies.

%prep
%setup
%autopatch -p1

%build
%cmake \
    -DSEMVER_OPT_BUILD_TESTS=%{?_with_check:ON}%{!?_with_check:OFF} \
    -DSEMVER_OPT_BUILD_EXAMPLES=OFF
%cmake_build

%install
%cmake_install

# Sanitize doc files location
install -d %buildroot%_docdir
mv %buildroot{%_datadir,%_docdir}/%name
install -p -m644 -t %buildroot%_docdir/%name \
    README.md CHANGELOG.md doc/*.md

%check
%ctest

%files devel
%doc %_docdir/%name
%_includedir/%name.hpp
%_datadir/cmake/%name

%changelog
* Fri Nov 20 2026 Valery Zabrovsky <brow@altlinux.org> 1.0.1-alt1
- Initial build for ALT Sisyphus.
