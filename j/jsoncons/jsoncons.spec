Name: jsoncons
Version: 1.10.0
Release: alt1
Summary: Header-only C++ JSON library

License: BSL-1.0
Group: Development/C++
Url: https://github.com/danielaparker/jsoncons
# Source-url: https://github.com/danielaparker/jsoncons/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
BuildArch: noarch
BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++

%description
A C++ library for constructing JSON values and converting between JSON
and C++ data structures, with support for JSONPath, CBOR and MessagePack.

%package -n lib%name-devel
Summary: Development headers and CMake configuration for jsoncons
Group: Development/C++

%description -n lib%name-devel
Development headers and CMake configuration for the jsoncons library.

%prep
%setup

%build
%cmake -DCMAKE_BUILD_TYPE=Release -DJSONCONS_BUILD_TESTS=OFF
%cmake_build

%install
%cmake_install

%files -n lib%name-devel
%doc LICENSE README.md
%_includedir/jsoncons/
# Obsolete header references two removed implementation headers.
%exclude %_includedir/jsoncons/staj_event_reader.hpp
%_includedir/jsoncons_ext/
%_cmakedir_noarch/jsoncons/

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 1.10.0-alt1
- initial build for Sisyphus.

