%define _unpackaged_files_terminate_build 1
%define abiversion 2
%def_enable tests

Name: mongo-c-driver
Version: 2.5.6
Release: alt1
Summary: MongoDB C driver, version 2
Group: System/Libraries
License: Apache-2.0 and ISC and MIT and Zlib
URL: https://github.com/mongodb/mongo-c-driver
VCS: https://github.com/mongodb/mongo-c-driver.git

Source: %name-%version.tar
Patch: alt-fix-test-for-i586.patch
Patch1: alt-skip-offline-failing-tests.patch
BuildRequires: rpm-build-cmake
BuildRequires: gcc-c++
BuildRequires: pkgconf
BuildRequires: libssl-devel
BuildRequires: libsasl2-devel
BuildRequires: zlib-devel
BuildRequires: libsnappy-devel
BuildRequires: libzstd-devel
BuildRequires: libutf8proc-devel
BuildRequires: python3-module-sphinx

%description
Version 2 of mongo-c-driver, a client library written in C for MongoDB.

%package -n mongo-c-driver-tools
Group: Development/Tools
Summary: Utilities for MongoDB C driver version 2

%description -n mongo-c-driver-tools
Command-line utilities for version 2 of the MongoDB C driver.

%package -n libmongoc%abiversion
Group: System/Libraries
Summary: MongoDB C driver version 2 shared library

%description -n libmongoc%abiversion
Version 2 of the shared MongoDB C driver library.

%package -n libmongoc%abiversion-devel
Group: Development/C
Summary: Development files for MongoDB C driver version 2
Conflicts: libmongoc-devel
Requires: libmongoc%abiversion = %EVR
Requires: libbson%abiversion-devel = %EVR
Requires: libssl-devel
Requires: libsasl2-devel
Requires: libutf8proc-devel
Requires: pkgconf

%description -n libmongoc%abiversion-devel
This package contains the header files and development libraries
for version 2 of the mongo-c-driver.

%package -n libbson%abiversion
Group: System/Libraries
Summary: A BSON utility library, version 2

%description -n libbson%abiversion
Version 2 of libbson is a library providing useful routines related to building,
parsing, and iterating BSON documents.

%package -n libbson%abiversion-devel
Summary: Development files for BSON utility library version 2
Group: Development/C
Conflicts: libbson-devel
Requires: libbson%abiversion = %EVR

%description -n libbson%abiversion-devel
Header files and development libraries for version 2 of libbson.

%prep
%setup
%patch -p1
%patch1 -p1
cp src/libbson/THIRD_PARTY_NOTICES libbson-THIRD_PARTY_NOTICES

%build
%cmake \
    %{?_disable_tests:-DENABLE_TESTS=OFF} \
    -DENABLE_UNINSTALL=OFF \
    -DENABLE_STATIC=BUILD_ONLY \
    -DENABLE_STATIC_LIBBSON_INSTALL=OFF \
    -DENABLE_ZLIB=SYSTEM \
    -DUSE_BUNDLED_UTF8PROC=OFF \
    -DENABLE_MAN_PAGES=ON

%cmake_build

%install
%cmake_install
# Upstream installs copies of the source documentation here.
# Package the license notices with each library instead of
# conflicting with the 1.x ABI.
rm -rf %buildroot%_datadir/%name

%check
%if_enabled tests
export MONGOC_TEST_OFFLINE=on
export MONGOC_TEST_SKIP_LIVE=on
%cmake_build --target test-libmongoc
testbin=$(find . -type f -name test-libmongoc -perm -u+x -print -quit)
test -n "$testbin"
"$testbin"
%endif

%files -n mongo-c-driver-tools
%doc COPYING THIRD_PARTY_NOTICES NEWS README.rst
%_bindir/mongoc2-stat

%files -n libmongoc%abiversion
%doc COPYING THIRD_PARTY_NOTICES NEWS README.rst
%_libdir/libmongoc%abiversion.so.*

%files -n libmongoc%abiversion-devel
%_includedir/mongoc-%version
%_libdir/libmongoc%abiversion.so
%_pkgconfigdir/mongoc%abiversion.pc
%_libdir/cmake/mongoc-%version
%_man3dir/mongoc*.3*

%files -n libbson%abiversion
%doc COPYING libbson-THIRD_PARTY_NOTICES NEWS README.rst
%_libdir/libbson%{abiversion}.so.*

%files -n libbson%abiversion-devel
%_includedir/bson-%version
%_libdir/libbson%abiversion.so
%_pkgconfigdir/bson%abiversion.pc
%_libdir/cmake/bson-%version
%_man3dir/bson*.3*
%_man3dir/libbson*.3*

%changelog
* Thu Oct 15 2026 Vladislav Eliseev <general@altlinux.org> 2.5.6-alt1
- Initial build for ALT.
