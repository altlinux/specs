%define _unpackaged_files_terminate_build 1

%def_with check

Name: mapbox-variant
Version: 1.2.0
Release: alt1

Summary: C++11/C++14 Variant
License: BSD-3-Clause OR BSL-1.0
Group: Development/C++
URL: https://github.com/mapbox/variant
VCS: https://github.com/mapbox/variant

Source: %name-%version.tar
Patch: %name-%version-%release.patch

%if_with check
BuildRequires: gcc-c++
%endif

%description
A header-only alternative to boost::variant for C++11 and C++14.

%package devel
Summary: %summary
Group: Development/C++
BuildArch: noarch
Provides: %name = %EVR

%description devel
A header-only alternative to boost::variant for C++11 and C++14.

%prep
%setup
%autopatch -p1

%build
%if_with check
%make_build out/unit
%endif

%install
install -d %buildroot%_includedir
cp -a include/mapbox %buildroot%_includedir

%check
out/unit

%files devel
%doc LICENSE README.md CHANGELOG.md doc/*.md
%_includedir/mapbox

%changelog
* Tue Dec 01 2026 Valery Zabrovsky <brow@altlinux.org> 1.2.0-alt1
- Initial build for ALT Sisyphus.
