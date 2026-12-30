Name: zmij
Version: 1.2
Release: alt1

Summary: Fast floating-point-to-string conversion library for C and C++
License: MIT or BSL-1.0
Group: Development/C++
URL: https://github.com/vitaut/zmij
VCS: https://github.com/vitaut/zmij

%define soversion 0

Source: %name-%version.tar
# Emulate the 64-bit-only SSE4.1 intrinsics with SSE2 on 32-bit targets.
Patch: zmij-sse41-32bit.patch

BuildRequires: cmake ctest gcc-c++

%description
Zmij is a fast floating-point-to-string conversion library for C and
C++.  It provides a round-trip guarantee, the shortest decimal
representation similar to Python's default output, and correct
rounding, while being several times faster than common standard
library implementations.

%package -n lib%name%soversion
Summary: Shared library of zmij
Group: System/Libraries

%package -n lib%name-devel
Summary: Development files for zmij
Group: Development/C++

%description -n lib%name%soversion
Shared library of zmij, a fast floating-point-to-string conversion
library for C and C++.

%description -n lib%name-devel
Headers, the shared library symlink and CMake package config files
for developing C and C++ applications with zmij.

%prep
%setup
%patch -p1
# Upstream builds a versionless library; give it an soname.
cat >> CMakeLists.txt << 'EOF'
set_target_properties(zmij PROPERTIES
  VERSION %soversion SOVERSION %soversion)
EOF

%build
%cmake -DZMIJ_EXAMPLE=OFF -DBUILD_SHARED_LIBS=ON
%cmake_build

%install
%cmake_install

%check
%cmake_build --target test

%files -n lib%name%soversion
%_libdir/libzmij.so.*

%files -n lib%name-devel
%doc LICENSE README.md
%_includedir/zmij.h
%_includedir/zmij-to-chars.h
%_libdir/libzmij.so
%_libdir/cmake/zmij

%changelog
* Tue Nov 24 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.2-alt1
- 1.2 released
