%define _unpackaged_files_terminate_build 1

%define abiversion 600

Name:    raylib
Version: 6.0
Release: alt1

Summary: C library for games and graphical applications
License: Zlib
Group:   Development/C
Url:     https://www.raylib.com
Vcs:     https://github.com/raysan5/raylib.git

Source: %name-%version.tar

BuildRequires(pre): cmake
BuildRequires: gcc-c++
BuildRequires: libXrandr-devel
BuildRequires: libGL-devel
BuildRequires: libX11-devel
BuildRequires: libglfw3-devel

%description
raylib is highly inspired by Borland BGI graphics lib and by XNA framework and
it's especially well suited for prototyping, tooling, graphical applications,
embedded systems and education.

raylib is a programming library to enjoy videogames programming;
no fancy interface, no visual helpers, no debug button ...just coding
in the most pure spartan-programmers way.
Ready to learn? Jump to https://www.raylib.com/examples.html

%package -n libraylib%abiversion
Summary: Shared library for games and graphical applications
Group: System/Libraries
# OpenURL() uses xdg-open to launch the default browser.
Requires: xdg-utils
# The bundled miniaudio backend loads ALSA and PulseAudio dynamically with dlopen.
Requires: libalsa
Requires: libpulseaudio

%description -n libraylib%abiversion
This package contains the raylib shared library, required to run
applications built with raylib.

%package -n libraylib-devel
Summary: Devel files for raylib
Group: Development/C
Requires: libraylib%abiversion = %EVR
# raylib.pc lists glfw3 in Requires.private.
Requires: libglfw3-devel

%description -n libraylib-devel
raylib is a C library for creating games and graphical applications.
It provides support for 2D and 3D graphics, audio and input handling,
and is suitable for prototyping, tooling and education.

This package contains the header files, pkg-config metadata and CMake
configuration files needed to develop applications with raylib.

%prep
%setup

%build
%cmake \
	-DBUILD_EXAMPLES=ON \
	-DBUILD_SHARED_LIBS=ON \
	-DUSE_EXTERNAL_GLFW=ON \
	-DOpenGL_GL_PREFERENCE=GLVND \
	-DPLATFORM=Desktop
%cmake_build

%install
%cmake_install

%files -n libraylib%abiversion
%doc *.md LICENSE
%_libdir/libraylib.so.%abiversion
%_libdir/libraylib.so.%version.0

%files -n libraylib-devel
%_includedir/*.h
%_libdir/libraylib.so
%_pkgconfigdir/raylib.pc
%_cmakedir/raylib/

%changelog
* Mon Dec 07 2026 Nikita Shmatko <nash@altlinux.org> 6.0-alt1
- New version 6.0 (Fixes: CVE-2025-15533, CVE-2025-15534).
- Renamed the runtime package to libraylib600 to follow SharedLibsPolicy.
- Added missing dependencies for ALSA, PulseAudio, xdg-open and pkg-config.

* Wed Mar 11 2026 Nikita Shmatko <nash@altlinux.org> 5.5-alt2
- Renamed raylib package to libraylib.
- Added ABI versioning.

* Tue Oct 21 2025 Nikita Shmatko <nash@altlinux.org> 5.5-alt1
- Initial build for Sisyphus.
