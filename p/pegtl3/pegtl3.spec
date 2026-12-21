Name: pegtl3
Version: 3.2.9
Release: alt1
Summary: Parsing Expression Grammar Template Library version 3

License: MIT
Group: Development/C++
Url: https://github.com/taocpp/PEGTL
# Source-url: https://github.com/taocpp/PEGTL/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
BuildArch: noarch
BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++ /usr/bin/ctest

%description
PEGTL 3 is a C++17 header-only parsing library, installed in a separate
prefix to coexist with the legacy pegtl package.

%package -n lib%name-devel
Summary: Development files for PEGTL 3
Group: Development/C++

%description -n lib%name-devel
Development headers and CMake configuration for PEGTL 3.
Use find_package(pegtl3 CONFIG) and the taocpp::pegtl target.

%prep
%setup

%build
%cmake -DCMAKE_BUILD_TYPE=Release \
    -DPEGTL_BUILD_TESTS=ON -DPEGTL_BUILD_EXAMPLES=OFF \
    -DPEGTL_INSTALL_INCLUDE_DIR=include/pegtl3 \
    -DPEGTL_INSTALL_CMAKE_DIR=share/cmake/pegtl3 \
    -DPEGTL_INSTALL_DOC_DIR=share/doc/pegtl3-%version
%cmake_build

%install
%cmake_install
mv %buildroot%_cmakedir_noarch/pegtl3/pegtl-config.cmake \
    %buildroot%_cmakedir_noarch/pegtl3/pegtl3-config.cmake
mv %buildroot%_cmakedir_noarch/pegtl3/pegtl-config-version.cmake \
    %buildroot%_cmakedir_noarch/pegtl3/pegtl3-config-version.cmake

%check
ctest --test-dir %_cmake__builddir --output-on-failure

%files -n lib%name-devel
%doc LICENSE README.md
%_includedir/pegtl3/
%_cmakedir_noarch/pegtl3/
%_docdir/pegtl3-%version/

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 3.2.9-alt1
- initial build for Sisyphus.

