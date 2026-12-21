Name: span-lite
Version: 0.11.0
Release: alt1
Summary: C++20-like span for C++98 and later

License: BSL-1.0
Group: Development/C++
Url: https://github.com/nonstd-lite/span-lite
# Source-url: https://github.com/nonstd-lite/span-lite/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
BuildArch: noarch
# Packaging reference: sheriffkorov task 365333, tag 0.11.0-alt1.
BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++

%description
A C++20-like span for C++98, C++11 and later in a single-file header-only
library. It provides a bounds-aware view over contiguous sequences.

%package -n lib%name-devel
Summary: Development headers for span-lite
Group: Development/C++

%description -n lib%name-devel
Development headers for the span-lite C++ library.

%prep
%setup

%build
%cmake -DCMAKE_BUILD_TYPE=Release -DSPAN_LITE_OPT_BUILD_TESTS=OFF -DSPAN_LITE_EXPORT_PACKAGE=OFF -DCMAKE_INSTALL_LIBDIR=share
%cmake_build

%install
%cmake_install

%files -n lib%name-devel
%doc LICENSE.txt README.md
%_includedir/nonstd/
%_cmakedir_noarch/span-lite/

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 0.11.0-alt1
- initial build for Sisyphus.

