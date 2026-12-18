%define _unpackaged_files_terminate_build 1

# Upstream sets no SOVERSION, so each library starts at ABI 0.
%define client_abi 0
%define servercore_abi 0
%define zeromq_abi 0

# Build the desktop server and its private transport plugins.
%def_with application

# Add ZeroMQ support alongside local sockets.
%def_with zeromq

# Default to the ZeroMQ setting because the Python client uses only ZeroMQ.
%if_with zeromq
%def_with python3
%else
%def_without python3
%endif

# Enable SOAP access to ezHPC UIT queues.
%def_without ezHPC

# Generate the HTML API reference with Doxygen.
%def_with docs

# Run the upstream Qt and Python tests.
%def_with check

Name:    molequeue
Version: 0.9.0
Release: alt2

Summary: Desktop integration of high performance computing resources
Group: Sciences/Chemistry
License: BSD-3-Clause
URL: https://www.openchemistry.org/projects/molequeue/
VCS: https://github.com/OpenChemistry/molequeue

Source: %name-%version.tar
Source2: %name.desktop

Patch1: molequeue-0.9.0-alt-versions.patch
Patch2: molequeue-0.9.0-alt-sdk.patch
Patch3: molequeue-0.9.0-alt-rpc-shutdown.patch
Patch4: molequeue-0.9.0-alt-python3.patch
Patch5: molequeue-0.9.0-alt-tests.patch
Patch6: molequeue-0.9.0-alt-modern-api.patch
Patch7: molequeue-0.9.0-alt-test-sockets.patch

BuildRequires(pre): rpm-build-cmake
%{?_with_python3:BuildRequires(pre): rpm-build-python3}
BuildRequires: gcc-c++ qt5-base-devel
%{?_with_docs:BuildRequires: doxygen}
%{?_with_zeromq:BuildRequires: libzeromq-cpp-devel pkg-config}
%if_with application
# Remote queues invoke ssh and scp directly.
Requires: openssh-clients
# The old runtime shipped the plugins now owned by the application.
Obsoletes: lib%name < 0.9.0-alt2
%{?_with_ezHPC:BuildRequires: kde5-kdsoap-devel qt5-xmlpatterns-devel}
%endif
# Only the application and the Python client register tests with CTest.
%if %{with check} && (%{with application} || %{with python3})
BuildRequires: ctest
%{?_with_application:BuildRequires: desktop-file-utils xvfb-run stalonetray}
%{?_with_python3:BuildRequires: python3-module-zmq python3-module-tornado}
%endif

%description
MoleQueue is an open-source, cross-platform, system-tray resident desktop
application for abstracting, managing, and coordinating the execution of tasks
both locally and on remote computational resources. Users can set up local and
remote queues that describe where the task will be executed. Each queue can
have programs, with templates to facilitate the execution of the program. Input
files can be staged, and output files collected using a standard interface.
Some highlights:

* Open source distributed under the liberal 3-clause BSD license
* Cross platform with nightly builds on Linux, Mac OS X and Windows
* Intuitive interface designed to be useful to whole community
* Support for local execution and remote schedulers (SGE, PBS, SLURM)
* System tray resident application managing queue of queues and job lifetime
* Simple, lightweight JSON-RPC 2.0 based communication over local sockets
* Qt 5 client library for simple integration in Qt applications


%package -n lib%name-client%client_abi
Summary: MoleQueue Qt client library
Group: System/Libraries

%description -n lib%name-client%client_abi
Qt client library for submitting and tracking jobs on a MoleQueue server.

%package -n lib%name-servercore%servercore_abi
Summary: MoleQueue server core library
Group: System/Libraries

%description -n lib%name-servercore%servercore_abi
Core library for MoleQueue connections and JSON-RPC messages.

%if_with zeromq
%package -n lib%name-zeromq%zeromq_abi
Summary: MoleQueue ZeroMQ transport library
Group: System/Libraries

%description -n lib%name-zeromq%zeromq_abi
ZeroMQ connections and listeners for MoleQueue.
%endif

%package -n lib%name-devel
Summary: Development files for MoleQueue
Group: Development/C++
Requires: lib%name-client%client_abi = %EVR
Requires: lib%name-servercore%servercore_abi = %EVR
# The exported CMake targets require Qt Network and optionally cppzmq.
Requires: qt5-base-devel
%if_with zeromq
Requires: lib%name-zeromq%zeromq_abi = %EVR
Requires: libzeromq-cpp-devel pkg-config
%endif
# The old runtime owns the unversioned .so paths needed for linker symlinks.
Conflicts: lib%name < 0.9.0-alt2

%description -n lib%name-devel
This package contains libraries and header files for developing
applications that use %name.


%if_with python3
%package -n python3-module-%name
BuildArch: noarch
Summary: Python 3 client for MoleQueue
Group: Development/Python3

%description -n python3-module-%name
Python 3 client for communicating with a MoleQueue server over ZeroMQ.
%endif


%if_with docs
%package doc
Summary: HTML documentation of %name
BuildArch: noarch
Group: Development/Documentation

%description doc
HTML documentation of %name.
%endif

%prep
%setup
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1

%build
%cmake \
 -DCMAKE_BUILD_TYPE:STRING=Release \
 -DENABLE_RPATH:BOOL=OFF \
 -DENABLE_TESTING:BOOL=%{with check} \
 -DBUILD_DOCUMENTATION:BOOL=%{with docs} \
 -DMoleQueue_BUILD_APPLICATION:BOOL=%{with application} \
 -DMoleQueue_BUILD_PYTHON:BOOL=%{with python3} \
 -DUSE_ZERO_MQ:BOOL=%{with zeromq} \
 -DMoleQueue_USE_EZHPC_UIT:BOOL=%{with ezHPC}
%cmake_build

%if_with docs
%cmake_build --target documentation
%endif

%install
%cmake_install
# Package documentation per RPM instead of using the upstream directory.
rm -r %buildroot%_datadir/doc/MoleQueue/molequeue

%if_with application
install -Dm644 molequeue/app/icons/%name.png %buildroot%_iconsdir/hicolor/32x32/apps/%name.png
install -Dm644 %SOURCE2 %buildroot%_desktopdir/%name.desktop
%endif

# Skip CTest for library-only builds, which have no tests.
%if %{with check} && (%{with application} || %{with python3})
%check
%if %{with application}
desktop-file-validate %buildroot%_desktopdir/%name.desktop
# The client-server test starts MoleQueue, which needs a system tray under Xvfb.
xvfb-run -a sh -ec '
    stalonetray --geometry 1x1+0+0 &
    # Stop the tray even if CTest fails.
    trap "kill $!" EXIT
    %ctest --no-tests=error
'
%else
# The Python tests run without a display.
%ctest --no-tests=error
%endif
%endif

%if_with application
%files
%doc LICENSE README.md
%_bindir/%name
%_libdir/%name/
%_desktopdir/%name.desktop
%_iconsdir/hicolor/32x32/apps/%name.png
%if %{with ezHPC}
%_datadir/%name/certs/
%endif
%endif

%files -n lib%name-client%client_abi
%doc LICENSE
%_libdir/libMoleQueueClient.so.%{client_abi}*

%files -n lib%name-servercore%servercore_abi
%doc LICENSE
%_libdir/libMoleQueueServerCore.so.%{servercore_abi}*

%if_with zeromq
%files -n lib%name-zeromq%zeromq_abi
%doc LICENSE
%_libdir/libMoleQueueZeroMq.so.%{zeromq_abi}*
%endif

%files -n lib%name-devel
%_libdir/cmake/%name/
%_includedir/%name/
%_libdir/libMoleQueue*.so

%if_with python3
%files -n python3-module-%name
%doc LICENSE
%python3_sitelibdir_noarch/%name
%endif

%if_with docs
%files doc
%doc README.md %_target_platform/docs/html
%doc LICENSE
%endif

%changelog
* Tue Dec 15 2026 Valentin Sokolov <sova@altlinux.org> 0.9.0-alt2
- Split runtime libraries by SONAME and fixed CMake exports.
- Ported the ZeroMQ client to Python 3 and fixed RPC shutdown.
- Updated Qt and cppzmq calls and corrected the reported version.
- Enabled upstream tests by default and fixed desktop categories.

* Fri Feb 13 2026 Valentin Sokolov <sova@altlinux.org> 0.9.0-alt1
- Initial build for Sisyphus.

