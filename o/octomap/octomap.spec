%define _unpackaged_files_terminate_build 1

%def_with check

%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}

%define abiversion 1.10

Name:    octomap
Version: 1.10.1
Release: alt1

Summary: Probabilistic 3D mapping framework based on octrees
License: BSD-3-Clause
Group:   Development/C++
Url:     https://octomap.github.io
Vcs:     https://github.com/OctoMap/octomap.git

Source: octomap-%version.tar
# GPLv3 text for the LGPLv3 icons.
Source1: OXYGEN-ICONS-GPL-3.0.txt
Patch0: octomap-1.10.1-alt-fix-install-paths-and-disable-static.patch
Patch1: octomap-1.10.1-alt-fix-cmake-dependencies.patch

BuildRequires(pre): cmake ninja-build
BuildRequires: gcc-c++
BuildRequires: doxygen
BuildRequires: qt5-base-devel
BuildRequires: libQGLViewer-devel
BuildRequires: libGL-devel libGLU-devel

%if_with check
BuildRequires: ctest
%endif

Requires: liboctomap%abiversion = %EVR

%description
OctoMap implements probabilistic 3D occupancy mapping using octrees.
This package contains command-line tools for creating, converting and
working with OctoMap maps.

%package -n liboctomap%abiversion
Summary: Shared libraries for OctoMap 3D mapping
Group: System/Libraries
Obsoletes: liboctomap < 1.10.1

%description -n liboctomap%abiversion
This package provides the OctoMap and octomath shared libraries for
probabilistic 3D occupancy mapping using octrees.

%package -n liboctomap-devel
Summary: Development files for OctoMap
Group: Development/C++
Requires: liboctomap%abiversion = %EVR
Provides: octomap-devel = %EVR
Obsoletes: octomap-devel < 1.10.1

%description -n liboctomap-devel
This package contains headers, linker symlinks, pkg-config metadata and
CMake package files for developing applications with OctoMap.

%package -n libdynamicedt3d%abiversion
Summary: Incrementally updatable Euclidean distance transforms in 3D
Group: System/Libraries
Requires: liboctomap%abiversion = %EVR
Obsoletes: libdynamicedt3d < 1.10.1

%description -n libdynamicedt3d%abiversion
The dynamicEDT3D library implements an incrementally updatable Euclidean
distance transform in 3D. Its OctoMap wrapper propagates changes in an
OctoMap occupancy map to the distance transform.

%package -n libdynamicedt3d-devel
Summary: Development files for dynamicEDT3D
Group: Development/C++
Requires: liboctomap-devel = %EVR
Requires: libdynamicedt3d%abiversion = %EVR
Obsoletes: dynamicedt3d-devel < 1.10.1

%description -n libdynamicedt3d-devel
This package contains headers, linker symlinks, pkg-config metadata and
CMake package files for developing applications with dynamicEDT3D.

%package -n octovis
Summary: Qt-based 3D viewer for OctoMap
License: GPL-2.0-or-later AND LGPL-3.0-only
Group: Development/C++
Requires: octomap = %EVR
Requires: liboctovis%abiversion = %EVR

%description -n octovis
Octovis is a Qt-based 3D visualization tool for OctoMap maps, built on
top of libQGLViewer and OpenGL.

%package -n liboctovis%abiversion
Summary: Shared library for OctoMap visualization
License: GPL-2.0-or-later
Group: System/Libraries
Obsoletes: liboctovis < 1.10.1

%description -n liboctovis%abiversion
This package provides the shared library for visualizing OctoMap maps
with libQGLViewer and OpenGL.

%package -n liboctovis-devel
Summary: Development files for Octovis
License: GPL-2.0-or-later
Group: Development/C++
Requires: liboctovis%abiversion = %EVR
Requires: liboctomap-devel = %EVR
Requires: octovis = %EVR
Requires: qt5-base-devel
Requires: libQGLViewer-devel
Requires: libGL-devel libGLU-devel
Obsoletes: octovis-devel < 1.10.1

%description -n liboctovis-devel
This package contains headers, linker symlinks and CMake package files
for developing applications with the Octovis visualization library.

%prep
%setup
%autopatch -p1
# Keep icon notices separate from the viewer's license text.
cp octovis/src/icons/LICENSE.txt ICONS-LICENSE.txt

# Copy the additional license into the build directory.
cp -p "%SOURCE1" OXYGEN-ICONS-GPL-3.0.txt

# Avoid the ciso646 warning promoted to an error by GCC 16.
test "$(grep -Fxc '#include <ciso646>' octomap/src/Pointcloud.cpp)" -eq 1
sed -i 's/^#include <ciso646>$/#include <version>/' \
    octomap/src/Pointcloud.cpp

# Export the OctoMap target instead of absolute staging paths.
test "$(grep -Fxc 'target_link_libraries(dynamicedt3d ${OCTOMAP_LIBRARIES})' \
    dynamicEDT3D/src/CMakeLists.txt)" -eq 1
test "$(grep -Fxc '  ${OCTOMAP_LIBRARIES}' octovis/CMakeLists_src.txt)" -eq 2
sed -i 's/^target_link_libraries(dynamicedt3d \${OCTOMAP_LIBRARIES})$/target_link_libraries(dynamicedt3d octomap)/' \
    dynamicEDT3D/src/CMakeLists.txt
sed -i 's/^  \${OCTOMAP_LIBRARIES}$/  octomap/' octovis/CMakeLists_src.txt

# Fix the library name and public dependency in pkg-config metadata.
test "$(grep -Fxc '    LIBS -ldynamicEDT3D' dynamicEDT3D/CMakeLists.txt)" -eq 1
test "$(grep -Fxc '    REQUIRES' dynamicEDT3D/CMakeLists.txt)" -eq 1
sed -i \
    -e 's/^    LIBS -ldynamicEDT3D$/    LIBS -ldynamicedt3d/' \
    -e 's/^    REQUIRES$/    REQUIRES octomap/' \
    dynamicEDT3D/CMakeLists.txt

# Keep free-space test samples away from voxel boundaries.
test "$(grep -Fxc \
    '        point3d endpoint ((float) x*0.02f+2.0f, (float) y*0.02f+2.0f, (float) z*0.02f+2.0f);' \
    octomap/src/testing/test_color_tree.cpp)" -eq 1
sed -i 's/\*0\.02f+2\.0f/*0.02f+2.001f/g' \
    octomap/src/testing/test_color_tree.cpp

%build
# Stage OctoMap so that the other subprojects use its installed CMake config.
STAGE="%_builddir/octomap-%version/.stage"
rm -rf "$STAGE"

%define _cmake__builddir build-octomap
pushd octomap
    %cmake
    %cmake_build
    DESTDIR="$STAGE" cmake --install build-octomap
popd

OCTOMAP_PREFIX="$STAGE%_prefix"
OCTOMAP_DIR="$STAGE%_libdir/cmake/octomap"

%define _cmake__builddir build-dynamicEDT3D
pushd dynamicEDT3D
    %cmake -DCMAKE_PREFIX_PATH="$OCTOMAP_PREFIX" \
        -Doctomap_DIR="$OCTOMAP_DIR"
    %cmake_build
popd

%define _cmake__builddir build-octovis
pushd octovis
    %cmake -DOCTOVIS_QT6=OFF \
        -DCMAKE_PREFIX_PATH="$OCTOMAP_PREFIX" \
        -Doctomap_DIR="$OCTOMAP_DIR"
    %cmake_build
popd

%install
%define _cmake__builddir build-octomap
pushd octomap
    %cmake_install
popd

%define _cmake__builddir build-dynamicEDT3D
pushd dynamicEDT3D
    %cmake_install
popd

%define _cmake__builddir build-octovis
pushd octovis
    %cmake_install
popd

%check
ctest --test-dir octomap/build-octomap --output-on-failure

%files
%doc README.md
%_bindir/binvox2bt
%_bindir/bt2vrml
%_bindir/compare_octrees
%_bindir/convert_octree
%_bindir/edit_octree
%_bindir/eval_octree_accuracy
%_bindir/graph2tree
%_bindir/log2graph

%files -n liboctomap%abiversion
%doc octomap/LICENSE.txt
%_libdir/liboctomap.so.%{abiversion}
%_libdir/liboctomap.so.%{abiversion}.*
%_libdir/liboctomath.so.%{abiversion}
%_libdir/liboctomath.so.%{abiversion}.*

%files -n liboctomap-devel
%_includedir/octomap
%_libdir/liboctomap.so
%_libdir/liboctomath.so
%_pkgconfigdir/octomap.pc
%dir %_cmakedir
%_cmakedir/octomap
%_datadir/octomap
%dir %_datadir/ament_index
%dir %_datadir/ament_index/resource_index
%dir %_datadir/ament_index/resource_index/packages
%_datadir/ament_index/resource_index/packages/octomap

%files -n libdynamicedt3d%abiversion
%doc dynamicEDT3D/LICENSE.txt
%_libdir/libdynamicedt3d.so.%{abiversion}
%_libdir/libdynamicedt3d.so.%{abiversion}.*

%files -n libdynamicedt3d-devel
%_includedir/dynamicEDT3D
%_libdir/libdynamicedt3d.so
%_pkgconfigdir/dynamicEDT3D.pc
%_cmakedir/dynamicEDT3D
%_datadir/dynamic_edt_3d
%dir %_datadir/ament_index
%dir %_datadir/ament_index/resource_index
%dir %_datadir/ament_index/resource_index/packages
%_datadir/ament_index/resource_index/packages/dynamicEDT3D

%files -n octovis
%doc octovis/src/icons/lgpl-3.0.txt ICONS-LICENSE.txt
%doc OXYGEN-ICONS-GPL-3.0.txt
%_bindir/octovis

%files -n liboctovis%abiversion
%doc octovis/LICENSE.txt
%_libdir/liboctovis.so.%{abiversion}
%_libdir/liboctovis.so.%{abiversion}.*

%files -n liboctovis-devel
%_includedir/octovis
%_libdir/liboctovis.so
%_datadir/octovis
%_cmakedir/octovis
%dir %_datadir/ament_index
%dir %_datadir/ament_index/resource_index
%dir %_datadir/ament_index/resource_index/packages
%_datadir/ament_index/resource_index/packages/octovis

%changelog
* Mon Dec 07 2026 Nikita Shmatko <nash@altlinux.org> 1.10.1-alt1
- New version 1.10.1.
- Renamed shared library packages to include ABI 1.10 and devel packages
  to use the lib prefix, keeping octomap-devel as a compatibility alias.
- Fixed CMake and pkg-config metadata for downstream builds.
- Corrected Octovis licensing and included the icon license texts.
- Fixed GCC 16 builds and enabled OctoMap tests.

* Wed Mar 11 2026 Nikita Shmatko <nash@altlinux.org> 1.10.0-alt2
- Added ABI versioning.

* Fri Jan 23 2026 Nikita Shmatko <nash@altlinux.org> 1.10.0-alt1
- Initial build for Sisyphus.
