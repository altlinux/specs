Name: hat-trie
Version: 0.7.1
Release: alt1
Summary: Header-only C++ hat-trie library

License: MIT
Group: Development/C++
Url: https://github.com/Tessil/hat-trie
# Source-url: https://github.com/Tessil/hat-trie/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
BuildArch: noarch
BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++

%description
Header-only C++ library providing a fast memory-efficient hash trie for strings.

%package -n lib%name-devel
Summary: Development headers for hat-trie
Group: Development/C++

%description -n lib%name-devel
Development headers for the hat-trie C++ library.

%prep
%setup

%build
%cmake -DCMAKE_BUILD_TYPE=Release
%cmake_build

%install
mkdir -p %buildroot%_includedir
cp -a include/tsl %buildroot%_includedir/

%files -n lib%name-devel
%doc LICENSE README.md
%_includedir/tsl/

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 0.7.1-alt1
- initial build for Sisyphus.

