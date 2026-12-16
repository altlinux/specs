Name: libexmdbpp
Version: 1.11
Release: alt1

Summary: C++ implementation of the exmdb wire protocol

License: AGPL-3.0-or-later
Group: System/Libraries
Url: https://github.com/grommunio/libexmdbpp
# Source-url: https://github.com/grommunio/libexmdbpp/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar
Patch0: add-delegation-rpc.patch

BuildRequires(pre): rpm-macros-cmake rpm-macros-python3
BuildRequires: rpm-build-cmake ctest gcc-c++ rpm-build-python3 python3-devel pybind11-devel

%description
C++ client library implementing the exmdb wire protocol for gromox.

%package -n libexmdbpp0
Summary: Shared library for the exmdb wire protocol

Group: System/Libraries

%description -n libexmdbpp0
Shared C++ client library for the exmdb wire protocol.

%package devel
Summary: Development files for libexmdbpp

Group: Development/C++

%description devel
Headers and CMake configuration for building exmdb clients.

%package -n python3-module-pyexmdb
Summary: Python bindings for the exmdb wire protocol

Group: Development/Python3

%description -n python3-module-pyexmdb
Python bindings to libexmdbpp for gromox clients including grommunio-admin-api.

%prep
%setup
%patch0 -p1

%build
%cmake -DCMAKE_BUILD_TYPE=Release \
    -DBUILD_PYEXMDB=ON \
    -DCMAKE_INSTALL_RPATH= \
    -DCMAKE_SKIP_INSTALL_RPATH=ON
%cmake_build

%check
ctest --test-dir %_target_platform --output-on-failure
PYTHONPATH="$PWD/%_target_platform" LD_LIBRARY_PATH="$PWD/%_target_platform" \
    python3 -c 'import pyexmdb; p = pyexmdb.TaggedPropval(0x3001001f, "ALT"); assert p.val == "ALT"; assert all(hasattr(pyexmdb.ExmdbQueries, n) for n in ("getSendAs", "getDelegates", "setSendAs", "setDelegates"))'

%install
%cmake_install

%files -n libexmdbpp0
%doc README.rst
%_libdir/libexmdbpp.so.0

%files devel
%_libdir/libexmdbpp.so
%_includedir/exmdbpp/
%_datadir/exmdbpp/

%files -n python3-module-pyexmdb
%python3_sitelibdir/pyexmdb*.so

%changelog
* Wed Dec 16 2026 Vitaly Lipatov <lav@altlinux.ru> 1.11-alt1
- initial build for ALT Sisyphus

