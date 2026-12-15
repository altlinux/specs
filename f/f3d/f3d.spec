%define _unpackaged_files_terminate_build 1
%define abiversion 4
%define c_api_abiversion 4
%define vtkext_abiversion 4

# Desktop features.
%def_with ui
%def_with clipboard
%def_with dmon
%def_with dialogs

# Video export and compressed geometry.
%def_with ffmpeg
%def_with draco

#Support HDF5
%def_with hdf5

#Support for OpenEXR images.
%def_with exr

#Support for WebP images.
%def_with webp

#Support for FBX, DAE, OFF, DXF, X and 3MF file formats.
%def_with assimp

#Support for ABC file format.
%def_with alembic

#Support for STEP, IGES, BREP, and XBF file formats.
%def_with occt

#Generate C bindings.
%def_with C

#Generate Java bindings.
%def_with java

#Generate Python3 bindings.
%def_with python3

# Run upstream tests, including software rendering under Xvfb.
%def_with check


Name: f3d
Version: 4.0.1
Release: alt1

Summary: Fast and minimalist 3D viewer
License: BSD-3-Clause AND BSD-2-Clause AND MIT AND OFL-1.1 AND Zlib
Group: Graphics

Url: https://f3d.app/
VCS: https://github.com/f3d-app/f3d

Source: %name-%version.tar
# LFS fixtures from v%version, without the noncommercial McUsd.usdz and its baseline.
Source1: %name-lfs-%version.tar

# Give cpp.req the versioned VTK headers without replacing dependency scanning.
%define __spec_autodep_custom_pre \
for directory in %_includedir/vtk-*; do \
    if [ -d "$directory" ]; then \
        CPLUS_INCLUDE_PATH="${CPLUS_INCLUDE_PATH:+$CPLUS_INCLUDE_PATH:}$directory"; \
    fi; \
done; \
export CPLUS_INCLUDE_PATH

Patch0: f3d-4.0.1-alt-vtk-api-version.patch
Patch1: f3d-4.0.1-alt-install-layout.patch
Patch2: f3d-4.0.1-alt-screenshot-test-order.patch
Patch3: f3d-4.0.1-alt-build-warnings.patch
Patch4: f3d-4.0.1-alt-mdl-bounds.patch
Patch5: f3d-4.0.1-alt-color-format-roundtrip.patch
Patch6: f3d-4.0.1-alt-image-compare-32bit.patch
Patch7: f3d-4.0.1-alt-camera-x87-precision.patch
Patch8: f3d-4.0.1-alt-vtk-test-exceptions.patch
Patch9: f3d-4.0.1-alt-watch-missing-files.patch
Patch10: f3d-4.0.1-alt-java-numeric-locale.patch
Patch11: f3d-4.0.1-alt-clipboard-test-lock.patch
Patch12: f3d-4.0.1-alt-glx-soname.patch
Patch13: f3d-4.0.1-alt-import-numeric-locale.patch


BuildRequires(pre): cmake

BuildRequires: /proc
BuildRequires: gcc-c++
BuildRequires: ninja-build
BuildRequires: libvtk-devel >= 9.4
BuildRequires: help2man
BuildRequires: libfreetype-devel
BuildRequires: cxxopts-devel >= 3.3.1
BuildRequires: nlohmann-json-devel

%if_with python3
BuildRequires(pre): rpm-build-python3
BuildRequires: pybind11-devel >= 3.0.0
%endif


%if_with java
BuildRequires(pre): rpm-build-java
BuildRequires: java-21-openjdk-devel
%endif

%{?_with_occt:BuildRequires: opencascade-devel >= 7.6.3}
%{?_with_exr:BuildRequires: openexr-devel >= 3.0.1}
%{?_with_webp:BuildRequires: libwebp-devel}
%{?_with_assimp:BuildRequires: libassimp-devel >= 5.4, libminizip-devel, libpoly2tri-devel}
%{?_with_alembic:BuildRequires: alembic-devel >= 1.8.5}
%{?_with_hdf5:BuildRequires: libhdf5-devel}
%{?_with_clipboard:BuildRequires: libxcb-devel libpng-devel}
%{?_with_ffmpeg:BuildRequires: libavcodec-devel >= 2:7.1, libavutil-devel}
%{?_with_draco:BuildRequires: libdraco-devel >= 1.5.6}
%if_with check
BuildRequires: ctest
BuildRequires: xvfb-run
BuildRequires: libglvnd-devel libEGL-mesa xorg-dri-swrast
BuildRequires: libglfw3-devel
%{?_with_python3:BuildRequires: python3-module-pytest python3-module-numpy}
%endif

%description
F3D is a fast and minimalist 3D viewer desktop application. It supports
many file formats, from digital content to scientific datasets
(including glTF, STL, STEP, PLY, OBJ, FBX, Alembic), can show animations
and supports thumbnails and many rendering and texturing options, including
real-time physically based rendering.


%package -n libf3d%abiversion
Summary: F3D C++ runtime library
Group: System/Libraries

%description -n libf3d%abiversion
This package contains the F3D C++ shared library.

%package -n libvtkext-f3d%vtkext_abiversion
Summary: F3D VTK extension runtime library
Group: System/Libraries

%description -n libvtkext-f3d%vtkext_abiversion
This package contains the shared VTK extensions used by F3D and its reader plugins.

%package -n lib%name-devel
Summary: Development files for f3d
Group: Development/C++
Requires: libf3d%abiversion = %EVR

%description -n lib%name-devel
This package contains development files for f3d.

%package -n lib%name-plugin-devel
Summary: SDK for developing F3D reader plugins
Group: Development/C++
Requires: lib%name-devel = %EVR
Requires: libvtkext-f3d%vtkext_abiversion = %EVR
Requires: libvtk-devel libglvnd-devel libX11-devel libfreetype-devel

%description -n lib%name-plugin-devel
This package contains the VTK extension headers and CMake tooling for F3D plugins.

%if_with python3
%package -n python3-module-%name
Summary: Python 3 bindings for f3d
Group: Development/Python3

%description -n python3-module-%name
This package contains Python 3 bindings for f3d.
%endif


%if_with C
%package -n libf3d_c_api%c_api_abiversion
Summary: F3D C API runtime library
Group: System/Libraries

%description -n libf3d_c_api%c_api_abiversion
This package contains the F3D C API shared library.

%package -n libf3d_c_api-devel
Summary: Development files for the F3D C API
Group: Development/C
Requires: libf3d_c_api%c_api_abiversion = %EVR
Requires: lib%name-devel = %EVR
# The old runtime owns the unversioned linker path.
Conflicts: libf3d-c < 4.0.1

%description -n libf3d_c_api-devel
This package contains headers, CMake files and pkg-config metadata for the F3D C API.
%endif


%if_with java
%package -n %name-java
Summary: Java bindings for f3d
Group: Development/Java
Requires: java-21-openjdk-headless

%description -n %name-java
This package contains Java bindings for f3d.
%endif


%prep
%setup %{?_with_check:-a1}
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1
%patch9 -p1
%patch10 -p1
%patch11 -p1
%patch12 -p1
%patch13 -p1
%if_with check
cp -a %name-lfs-%version/testing/. testing/
rm -r %name-lfs-%version
%endif


%build
%if_with java
export JAVA_HOME=%_prefix/lib/jvm/java-21-openjdk
%endif

%cmake \
    -GNinja \
    -DCMAKE_POLICY_DEFAULT_CMP0174=NEW \
    -DCMAKE_INSTALL_DOCDIR:PATH=%_docdir/libf3d%abiversion \
    -DCMAKE_SKIP_INSTALL_RPATH=ON \
    -DCMAKE_STRIP:FILEPATH= \
    -DCMAKE_SHARED_LINKER_FLAGS:STRING=-Wl,--enable-new-dtags \
    -DCMAKE_EXE_LINKER_FLAGS:STRING=-Wl,--enable-new-dtags \
    -DBUILD_SHARED_LIBS=ON \
    -DF3D_USE_EXTERNAL_CXXOPTS=ON \
    -DF3D_USE_EXTERNAL_NLOHMANN_JSON=ON \
%if_with check
    -DBUILD_TESTING:BOOL=ON \
%else
    -DBUILD_TESTING:BOOL=OFF \
%endif
    -DF3D_TESTING_ENABLE_RENDERING_TESTS=%{with check} \
    -DF3D_TESTING_ENABLE_LONG_TIMEOUT_TESTS=%{with check} \
    -DF3D_TESTING_ENABLE_GLX_TESTS=%{with check} \
    -DF3D_TESTING_ENABLE_EGL_TESTS=%{with check} \
    -DF3D_TESTING_ENABLE_OSMESA_TESTS=OFF \
    -DF3D_TESTING_ENABLE_EXTERNAL_GLFW=%{with check} \
    -DF3D_LINUX_GENERATE_MAN=ON \
    -DF3D_MODULE_RAYTRACING=OFF \
    -DF3D_MODULE_UI=%{with ui} \
    -DF3D_MODULE_CLIP=%{with clipboard} \
    -DF3D_MODULE_DMON=%{with dmon} \
    -DF3D_MODULE_TINYFILEDIALOGS=%{with dialogs} \
    -DF3D_MODULE_FFMPEG=%{with ffmpeg} \
    -DF3D_MODULE_EXR=%{with exr} \
    -DF3D_MODULE_WEBP=%{with webp} \
    -DF3D_PLUGIN_BUILD_HDF=%{with hdf5} \
    -DF3D_PLUGIN_BUILD_ALEMBIC=%{with alembic} \
    -DF3D_PLUGIN_BUILD_ASSIMP=%{with assimp} \
    -DF3D_PLUGIN_BUILD_DRACO=%{with draco} \
    -DF3D_PLUGIN_BUILD_OCCT=%{with occt} \
    -DF3D_LINUX_LIBRARY_LINK_ATOMIC=ON \
    -DF3D_BINDINGS_PYTHON=%{with python3} \
%if_with python3
    -DF3D_BINDINGS_PYTHON_INSTALL_DIR:PATH=%python3_sitelibdir/f3d \
%endif
    -DF3D_BINDINGS_C=%{with C} \
    -DF3D_BINDINGS_JAVA=%{with java}

%cmake_build

%install
%cmake_install

%check
LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=2 xvfb-run -a -s '-screen 0 1280x1024x24 -nolisten tcp' \
    %ctest --no-tests=error

%files
%_bindir/%name
%_datadir/bash-completion/completions/%name
%_datadir/applications/%name.desktop
%_datadir/applications/%name-plugin-*.desktop
%_datadir/%name
%_datadir/thumbnailers/%name-plugin-*.thumbnailer
%_datadir/mime/packages/%name-*-formats.xml
%_datadir/fish/vendor_completions.d/%name.fish
%_datadir/metainfo/app.f3d.F3D.metainfo.xml
%_datadir/zsh/site-functions/_%name
%_iconsdir/hicolor/*/apps/%name.*
%_iconsdir/HighContrast/scalable/apps/%name.svg
%_man1dir/%name.1.xz

%dir %_libdir/cmake/%name
%_libdir/cmake/%name/application-config.cmake
%_libdir/cmake/%name/f3dTargets*.cmake
%doc README.md

%files -n libf3d%abiversion
%_libdir/libf3d.so.%abiversion
%_libdir/libf3d.so.%abiversion.*
%_docdir/libf3d%abiversion

%files -n libvtkext-f3d%vtkext_abiversion
%_libdir/libvtkext-f3d.so.%vtkext_abiversion
%_libdir/libvtkext-f3d.so.%vtkext_abiversion.*
%doc LICENSE.md THIRD_PARTY_LICENSES.md

%files -n lib%name-devel
%_libdir/lib%name.so
%dir %_includedir/%name
%_includedir/%name/*.h
%exclude %_includedir/%name/plugin.h
%exclude %_includedir/%name/reader.h
%if_with C
%exclude %_includedir/%name/*_c_api.h
%endif
%dir %_libdir/cmake/%name
%_libdir/cmake/%name/f3dConfig*.cmake
%_libdir/cmake/%name/f3dLibraryTargets*.cmake
%_libdir/cmake/%name/f3dEmbed.cmake
%_libdir/cmake/%name/library-config.cmake
%_libdir/pkgconfig/%name.pc

%files -n lib%name-plugin-devel
%_libdir/libvtkext-f3d.so
%_includedir/%name/plugin.h
%_includedir/%name/reader.h
%_includedir/%name/vtk_ext
%_libdir/cmake/f3d_vtkext
%_libdir/cmake/%name/pluginsdk-config.cmake
%_libdir/cmake/%name/f3dPlugin.cmake
%_libdir/cmake/%name/f3dTest.cmake
%_libdir/cmake/%name/f3dVTKVersion.cmake
%_libdir/cmake/%name/*.in

%if_with python3
%files -n python3-module-%name
%python3_sitelibdir/%name
%endif


%if_with C
%files -n libf3d_c_api%c_api_abiversion
%_libdir/libf3d_c_api.so.%c_api_abiversion
%_libdir/libf3d_c_api.so.%c_api_abiversion.*
%doc LICENSE.md

%files -n libf3d_c_api-devel
%_libdir/libf3d_c_api.so
%_includedir/%name/*_c_api.h
%_libdir/cmake/%name/c_api-config.cmake
%_libdir/cmake/%name/f3dCApiTargets*.cmake
%_libdir/pkgconfig/f3d_c_api.pc
%endif


%if_with java
%files -n f3d-java
%_datadir/java/%name.jar
%_libdir/libf3d-java.so
%endif

%changelog
* Thu Nov 19 2026 Valentin Sokolov <sova@altlinux.org> 4.0.1-alt1
- Updated to version 4.0.1 (closes: #61458).
- Used the VTK 9.5.2 API checks for the ALT build of VTK.
- Split runtime libraries by SONAME and installed the C and plugin SDKs.
- Enabled optional FFmpeg video export and Draco support.
- Imported tagged Git LFS test data and ran upstream tests by default.
- Fixed MDL parsing and i586 color formatting, image comparison and camera fitting.
- Skipped architecture-specific tests affected by VTK rendering bugs.
- Kept missing files in watch mode until they became available.
- Used the C numeric locale for Java option parsing and scene loading.
- Serialized tests sharing the system clipboard.
- Used the GLX runtime library without development files.
- Fixed OBJ and PTS imports in locales with a decimal comma.

* Tue Mar 10 2026 Valentin Sokolov <sova@altlinux.org> 3.4.1-alt1
- Update to version 3.4.1.

* Thu Aug 21 2025 Valentin Sokolov <sova@altlinux.org> 3.2.0-alt1
- Update to version 3.2.0.

* Fri Apr 29 2025 Valentin Sokolov <sova@altlinux.org> 3.0.0-alt3
- Rebuild with libraries and bindings for python3

* Mon Feb 17 2025 Constantin Sunzow <protvin@altlinux.org> 3.0.0-alt2
- Rebuild against vtk 9.4.

* Fri Jan 24 2025 Anastasia Osmolovskaya <lola@altlinux.org> 3.0.0-alt1
- Updated to version 3.0.0.

* Tue Jan 07 2025 Anastasia Osmolovskaya <lola@altlinux.org> 2.5.1-alt1
- Updated to version 2.5.1.

* Wed Aug 07 2024 Anastasia Osmolovskaya <lola@altlinux.org> 2.5.0-alt1
- Initial build for ALT.
