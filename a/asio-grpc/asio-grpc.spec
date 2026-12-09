%define _unpackaged_files_terminate_build 1

%def_with check

Name: asio-grpc
Version: 3.7.0
Release: alt2

Summary: Asynchronous gRPC with Asio
License: Apache-2.0
Group: Networking/Other
URL: https://tradias.github.io/asio-grpc
VCS: https://github.com/Tradias/asio-grpc

Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake
BuildRequires: cmake
BuildRequires: gcc-c++
%if_with check
BuildRequires: ctest
BuildRequires: doctest-devel
BuildRequires: asio-devel
BuildRequires: boost-asio-devel
BuildRequires: boost-coroutine-devel
BuildRequires: boost-filesystem-devel
BuildRequires: boost-interprocess-devel
BuildRequires: libgrpc-devel
BuildRequires: grpc-plugins
BuildRequires: libcares-devel
BuildRequires: libre2-devel
BuildRequires: libprotobuf-devel
BuildRequires: zlib-devel
%endif

%description
An Executor, Networking TS and std::execution interface
to grpc::CompletionQueue for writing asynchronous gRPC clients
and servers using C++20 coroutines, Boost.Coroutines,
Asio's stackless coroutines, callbacks, sender/receiver and more.

%package devel
Summary: %summary
Group: Development/C++
BuildArch: noarch
Provides: %name = %EVR

%description devel
An Executor, Networking TS and std::execution interface
to grpc::CompletionQueue for writing asynchronous gRPC clients
and servers using C++20 coroutines, Boost.Coroutines,
Asio's stackless coroutines, callbacks, sender/receiver and more.

%prep
%setup
%autopatch -p1

%build
# cpp20 tests require libunifex
%cmake \
    -DASIO_GRPC_BUILD_TESTS=%{?_with_check:ON}%{!?_with_check:OFF} \
    -DASIO_GRPC_DISCOVER_TESTS=%{?_with_check:ON}%{!?_with_check:OFF} \
    -DASIO_GRPC_ENABLE_CPP20_TESTS_AND_EXAMPLES=OFF \
    -DASIO_GRPC_CMAKE_CONFIG_INSTALL_DIR=%_datadir/cmake/%name
%cmake_build

%install
%cmake_install

%check
%ctest

%files devel
%doc LICENSE README.md CONTRIBUTING.md doc/*.md
%_includedir/agrpc
%_datadir/cmake/%name

%changelog
* Wed Dec 09 2026 Valery Zabrovsky <brow@altlinux.org> 3.7.0-alt2
- Fix check macros expansion.

* Fri Dec 04 2026 Valery Zabrovsky <brow@altlinux.org> 3.7.0-alt1
- Initial build for ALT Sisyphus.
