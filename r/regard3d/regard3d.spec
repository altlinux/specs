%define        _unpackaged_files_terminate_build 1
%define        _stripped_files_terminate_build 1

Name:          regard3d
Version:       1.1.0
Release:       alt1
Summary:       A open source structure-from-motion program based on OpenMVG
License:       MIT
Group:         Graphics
Url:           http://www.regard3d.org/
Vcs:           https://github.com/rhiestan/Regard3D.git

Source:        %name-%version.tar
Patch:         opencv5.patch
BuildRequires(pre): rpm-macros-cmake
BuildRequires: /proc
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: libwxGTK3.2-devel
BuildRequires: boost-devel >= 1.53.0
BuildRequires: boost-filesystem-devel
BuildRequires: boost-locale-devel
BuildRequires: boost-geometry-devel
BuildRequires: libvlfeat-devel
BuildRequires: libopenmvg-devel
BuildRequires: libkgraph-devel
BuildRequires: libakaze-devel
BuildRequires: minilog-devel
BuildRequires: libgomp-devel
BuildRequires: hnswlib-devel
BuildRequires: libeasyexif-devel
BuildRequires: cpuid-devel
BuildRequires: kf5-kdelibs4support-devel
BuildRequires: cmake(OpenCV)
BuildRequires: cmake(Ceres)
BuildRequires: pkgconfig(eigen3-compat)
BuildRequires: pkgconfig(assimp)
BuildRequires: pkgconfig(lapack)
BuildRequires: pkgconfig(openblas)
BuildRequires: pkgconfig(libglvnd)
BuildRequires: pkgconfig(minizip)
BuildRequires: pkgconfig(poly2tri)
BuildRequires: pkgconfig(openscenegraph)
BuildRequires: pkgconfig(tbb)
BuildRequires: pkgconfig(jasper)
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(libglog)
BuildRequires: pkgconfig(SuiteSparse_config)
BuildRequires: pkgconfig(metis)
BuildRequires: pkgconfig(nlopt)
BuildRequires: pkgconfig(glu)
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(coinutils)
BuildRequires: pkgconfig(osi)
BuildRequires: pkgconfig(clp)
BuildRequires: pkgconfig(osi-clp)
BuildRequires: pkgconfig(lemon)

%add_optflags -Wno-dev

%description
Regard3D has been started as a hobby project in my spare time. I found several
great libraries and programs and decided to put them together by creating
Regard3D. As usual, the move from a hobby project to a program that everybody
can use is a big step. But since I also profited a lot from open-source
projects, I decided to release Regard3D to the public.

%package       devel
Summary:       A open source structure-from-motion program based on OpenMVG development package
Group:         Development/C

Requires:      cmake
Requires:      gcc-c++
Requires:      libwxGTK3.2-devel
Requires:      boost-devel >= 1.53.0
Requires:      boost-filesystem-devel
Requires:      boost-locale-devel
Requires:      boost-geometry-devel
Requires:      libvlfeat-devel
Requires:      libopenmvg-devel
Requires:      libkgraph-devel
Requires:      libakaze-devel
Requires:      minilog-devel
Requires:      libgomp-devel
Requires:      hnswlib-devel
Requires:      libeasyexif-devel
Requires:      cpuid-devel
Requires:      cmake(OpenCV)
Requires:      cmake(Ceres)
Requires:      pkgconfig(eigen3-compat)
Requires:      pkgconfig(assimp)
Requires:      pkgconfig(lapack)
Requires:      pkgconfig(openblas)
Requires:      pkgconfig(libglvnd)
Requires:      pkgconfig(openscenegraph)
Requires:      pkgconfig(tbb)
Requires:      pkgconfig(jasper)
Requires:      pkgconfig(libwebp)
Requires:      pkgconfig(libglog)
Requires:      pkgconfig(SuiteSparse_config)
Requires:      pkgconfig(metis)
Requires:      pkgconfig(nlopt)
Requires:      pkgconfig(glu)
Requires:      pkgconfig(sqlite3)
Requires:      pkgconfig(coinutils)
Requires:      pkgconfig(osi)
Requires:      pkgconfig(clp)
Requires:      pkgconfig(osi-clp)
Requires:      pkgconfig(lemon)

%description   devel
A open source structure-from-motion program based on OpenMVG development
package.

Regard3D has been started as a hobby project in my spare time. I found several
great libraries and programs and decided to put them together by creating
Regard3D. As usual, the move from a hobby project to a program that everybody
can use is a big step. But since I also profited a lot from open-source
projects, I decided to release Regard3D to the public.


%prep
%setup
%autopatch -p1

%build
cd src
%cmake_insource \
   -DMAKE_BUILD_TYPE:STRING=RelWithDebInfo \
   -DCMAKE_CONFIG_INSTALL_DIR:PATH='%_libdir/cmake/%name' \
   -DCMAKE_MODULE_PATH:PATH='%_datadir/cmake/Modules;%_libdir/cmake' \
   -DBUILD_SHARED_LIBS:BOOL=ON \
   -DOpenGL_GL_PREFERENCE:STRING=GLVND

%cmake_build

%install
cd src
%cmakeinstall_std

%files
%doc README.md
%_bindir/%name

%changelog
* Wed Dec 02 2026 Pavel Skrylev <majioa@altlinux.org> 1.1.0-alt1
- ^ 1.0.0 -> 1.1.0
- * Used CMake and pkg-config capabilities for library dependencies.
- ! Kept the OpenCV 5 port with the Sisyphus libraries.
- ! Restricted SSE compiler and linker flags to x86 targets.

* Wed Dec 02 2026 Pavel Skrylev <majioa@altlinux.org> 1.0.0-alt4
- ! Fixed OpenCV 5 discovery and updated feature headers.

* Sun Aug 02 2026 Pavel Skrylev <majioa@altlinux.org> 1.0.0-alt3
- ^ requirement for boost to 1.69
- - requires for boost system

* Tue Jan 27 2026 Pavel Skrylev <majioa@altlinux.org> 1.0.0-alt2
- ![NBTFS] by upgrade to wx3.2
- ^ updated to novel openMVG about oct 2025
- * some dep like sqlite3, hnswlib, and easyexif moved to eternal sources
- - removed flann dep because openMVG isn't use it anymore.

* Fri May 16 2025 Pavel Skrylev <majioa@altlinux.org> 1.0.0-alt1.1
- ![NBTFS] fix lost dep to boost geometry devel
- + devel package

* Thu Jul 30 2020 Pavel Skrylev <majioa@altlinux.org> 1.0.0-alt1
- initial build for Sisyphus
