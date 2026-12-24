%define _unpackaged_files_terminate_build 1

Name: gz-cmake
Version: 5.1.1
Release: alt2

Summary: A set of CMake modules that are used by the C++-based Gazebo projects
License: Apache-2.0
Group: Development/C++
Url: https://gazebosim.org/libs/cmake/
Vcs: https://github.com/gazebosim/gz-cmake

Source: %name-%version.tar
Patch: gz-cmake-alt-find-ogre-next.patch
Patch1: gz-cmake-5.1.1-upstream-python3.15.patch

BuildRequires(pre): cmake
BuildRequires(pre): rpm-build-python3
BuildRequires: gcc-c++

%description
gz-cmake provides a set of cmake modules that are used by the C++-based Gazebo
projects. These modules help to control the quality and consistency of the
Gazebo projects' build systems.

These modules are tailored to the Gazebo projects, so their use for non-Gazebo
projects might be limited, but they may serve as a useful reference for setting
up a modern cmake build system using good practices.

%prep
%setup
%autopatch -p1

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%doc README.md
%_datadir/cmake/gz-cmake
%_pkgconfigdir/gz-cmake.pc
%_datadir/gz/gz-cmake

%changelog
* Thu Dec 24 2026 Gleb F-Malinovskiy <glebfm@altlinux.org> 5.1.1-alt2
- Backported upstream commit for Python 3.15 support.

* Wed Jul 29 2026 Pavel Petrykin <silverducks@altlinux.org> 5.1.1-alt1
- New version.

* Fri Dec 19 2025 Pavel Petrykin <silverducks@altlinux.org> 5.0.0-alt1
- New version.

* Mon Nov 11 2024 Andrey Cherepanov <cas@altlinux.org> 4.0.0-alt1
- New version.

* Fri Mar 29 2024 Andrey Cherepanov <cas@altlinux.org> 3.5.0-alt1
- New version.

* Mon Oct 02 2023 Andrey Cherepanov <cas@altlinux.org> 3.4.1-alt1
- New version.

* Tue Aug 01 2023 Andrey Cherepanov <cas@altlinux.org> 3.3.0-alt1
- New version.

* Thu May 18 2023 Andrey Cherepanov <cas@altlinux.org> 2.16.0-alt1
- Initial build for Sisyphus.
