%define _unpackaged_files_terminate_build 1
%define abiversion 1

Name: mongo-cxx-driver
Version: 4.6.1
Release: alt1

Summary: MongoDB C++ driver libraries
License: Apache-2.0
Group: System/Libraries
URL: https://github.com/mongodb/mongo-cxx-driver
VCS: https://github.com/mongodb/mongo-cxx-driver.git

Source: %name-%version.tar
Patch: alt-fix-cmakelists-for-dis-clone.patch

BuildRequires: rpm-build-cmake
BuildRequires: gcc-c++
BuildRequires: libmongoc2-devel
BuildRequires: libbson2-devel

%description
The MongoDB C++ Driver provides a client library for accessing
MongoDB databases from C++ applications.

%package -n libmongocxx%abiversion
Summary: MongoDB C++ driver shared library
Group: System/Libraries

%description -n libmongocxx%abiversion
Shared MongoDB C++ driver library.

%package -n libmongocxx%abiversion-devel
Summary: Development files for MongoDB C++ driver
Group: Development/C++
Requires: libmongocxx%abiversion = %EVR
Requires: libbsoncxx%abiversion-devel = %EVR
Requires: libmongoc2-devel >= 2.5.6

%description -n libmongocxx%abiversion-devel
Headers and development files for MongoDB C++ driver.

%package -n libbsoncxx%abiversion
Summary: BSON C++ shared library
Group: System/Libraries

%description -n libbsoncxx%abiversion
Shared BSON C++ library.

%package -n libbsoncxx%abiversion-devel
Summary: Development files for BSON C++
Group: Development/C++
Requires: libbsoncxx%abiversion = %EVR
Requires: libbson2-devel >= 2.5.6

%description -n libbsoncxx%abiversion-devel
Headers and development files for BSON C++.

%prep
%setup
%patch -p1

%build
%cmake \
    -DBUILD_VERSION=%version \
    -DENABLE_UNINSTALL=OFF
%cmake_build

%install
%cmake_install

# The same source documents are packaged with the shared libraries
# below.
rm -rf %buildroot%_datadir/%name

%files -n libmongocxx%abiversion
%doc LICENSE README.md THIRD-PARTY-NOTICES
%_libdir/libmongocxx%abiversion.so.*

%files -n libmongocxx%abiversion-devel
%_includedir/mongocxx/
%_libdir/libmongocxx%abiversion.so
%_pkgconfigdir/libmongocxx%abiversion.pc
%_libdir/cmake/mongocxx-%version

%files -n libbsoncxx%abiversion
%doc LICENSE THIRD-PARTY-NOTICES
%_libdir/libbsoncxx%abiversion.so.*

%files -n libbsoncxx%abiversion-devel
%_includedir/bsoncxx/
%_libdir/libbsoncxx%abiversion.so
%_pkgconfigdir/libbsoncxx%abiversion.pc
%_libdir/cmake/bsoncxx-%version

%changelog
* Wed Oct 14 2026 Vladislav Eliseev <general@altlinux.org> 4.6.1-alt1
- Initial build for ALT.
