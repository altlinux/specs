%define _unpackaged_files_terminate_build 1

Name: CuraEngine-grpc-definitions
Version: 0.4.1
Release: alt1.g0872585a.1

Summary: gRPC definitions for CuraEngine
License: MIT
Group: Engineering
URL: https://github.com/Ultimaker/CuraEngine_grpc_definitions
VCS: https://github.com/Ultimaker/CuraEngine_grpc_definitions

Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake
BuildRequires: cmake

%description
gRPC proto definitions for CuraEngine.  These definitions are used
to generate the gRPC code for the CuraEngine gRPC plugin system.

%prep
%setup
%autopatch -p1

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%doc LICENSE README.md
%_datadir/curaengine_grpc_definitions
%_datadir/cmake/curaengine_grpc_definitions

%changelog
* Mon Dec 07 2026 Valery Zabrovsky <brow@altlinux.org> 0.4.1-alt1.g0872585a.1
- Initial build for ALT Sisyphus.
