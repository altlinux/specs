# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

%add_python3_path %_libdir/obs-scripting/
%add_python3_path %_datadir/obs/obs-modules/core/frontend-tools/scripts/

%define websocket_version 5.7.6
%define browser_version 2.27.6

# libcef is only built for these architectures
%ifarch x86_64 aarch64
%def_with browser
%else
%def_without browser
%endif

Name: obs-studio
Summary: Free and open source software for video recording and live streaming
Summary(ru_RU.UTF-8): Свободная программа для записи и трансляции видеопотока
Version: 33.0.3
Release: alt2
License: GPL-2.0-or-later
Group: Video
URL: https://obsproject.com/
VCS: https://github.com/obsproject/obs-studio.git
Source: %name-%version.tar
Source1: obs-websocket-%websocket_version.tar
Source2: obs-browser-%browser_version.tar

Patch: %name-%version-%release.patch
Patch1: obs-studio-33.0.1-alt-system-cef.patch
Patch2: obs-browser-2.27.5-alt-system-cef.patch
Patch3: obs-browser-2.27.5-alt-cef-api-version.patch
Patch4: obs-browser-2.27.5-alt-no-shared-texture.patch

# https://bugzilla.altlinux.org/47318
Requires: qt6-svg

# https://bugzilla.altlinux.org/53023
Requires: pipewire

%if_with browser
Requires: %name-plugin-browser = %EVR
%endif

BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-macros-luajit
BuildRequires(pre): rpm-build-python3
BuildRequires: python3-devel
BuildRequires: ninja-build
BuildRequires: libjansson-devel
BuildRequires: cmake gcc-c++
BuildRequires: extra-cmake-modules
BuildRequires: libGL-devel libGLU-devel
BuildRequires: libX11-devel libxcb-devel
BuildRequires: libalsa-devel
BuildRequires: libjack-devel
BuildRequires: libpulseaudio-devel 
BuildRequires: qt6-base-devel
BuildRequires: qt6-svg-devel
BuildRequires: pkgconfig(MagickCore)
BuildRequires: texlive-latex-base
BuildRequires: zlib-devel
BuildRequires: libcurl-devel
BuildRequires: libx264-devel
BuildRequires: libv4l-devel
BuildRequires: libswscale-devel libswresample-devel
BuildRequires: libavutil-devel libavformat-devel libavdevice-devel libavfilter-devel libavcodec-devel
BuildRequires: libvlc-devel
BuildRequires: fontconfig-devel libfreetype-devel libpng-devel libexpat-devel
BuildRequires: systemd-devel libudev-devel
BuildRequires: pkgconfig(dbus-1)
BuildRequires: swig
BuildRequires: libspeexdsp-devel
BuildRequires: websocketpp-devel
BuildRequires: pkgconfig(wayland-egl)
BuildRequires: pkgconfig(wayland-server)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-cursor)
BuildRequires: pkgconfig(gio-2.0) >= 2.76
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(libpci)
BuildRequires: pkgconfig(rnnoise)
BuildRequires: pipewire-libs-devel
BuildRequires: libdrm-devel
BuildRequires: libmbedtls-3.6-devel
BuildRequires: libuuid-devel
BuildRequires: libfdk-aac-devel
BuildRequires: libdatachannel-devel
BuildRequires: libuthash-devel
BuildRequires: nv-codec-headers
BuildRequires: nlohmann-json-devel
%{?_with_browser:BuildRequires: libcef-devel}
BuildRequires: simde-devel
%ifarch x86_64 aarch64
BuildRequires: libvpl-devel
%endif
BuildRequires: libqrcodegen-cpp-devel libqrcodegen-devel
BuildRequires: asio-devel
%ifarch %luajit_arches
BuildRequires: pkgconfig(luajit)
%endif

%add_python3_req_skip obspython

Obsoletes: %name-plugin-frontend-tools <= 0.26.0
Obsoletes: %name-plugin-image-source <= 0.26.0
Obsoletes: %name-plugin-alsa <= 0.26.0
Obsoletes: %name-plugin-capture <= 0.26.0
Obsoletes: %name-plugin-decklink <= 0.26.0
Obsoletes: %name-plugin-v4l2 <= 0.26.0
Obsoletes: %name-plugin-ffmpeg <= 0.26.0
Obsoletes: %name-plugin-filters <= 0.26.0
Obsoletes: %name-plugin-outputs <= 0.26.0
Obsoletes: %name-plugin-transitions <= 0.26.0
Obsoletes: %name-plugin-rtmp-services <= 0.26.0
Obsoletes: %name-plugin-freetype2 <= 0.26.0
Obsoletes: %name-plugin-vlc-video <= 0.26.0
Obsoletes: %name-plugin-x264 <= 0.26.0
Obsoletes: %name-plugin-jack <= 29.1.0
Obsoletes: %name-plugin-pulseaudio <= 29.1.0
Obsoletes: %name-plugin-pipewire <= 29.1.0
Obsoletes: %name-base <= 29.1.0

Provides: %name-base = %EVR

%description
Free and open source software for video recording and live streaming.

%description -l ru_RU.UTF-8
Свободная программа для записи и трансляции видеопотока.

%if_with browser
%package plugin-browser
Summary: Browser source plugin for %name (Chromium Embedded Framework)
Group: Video
Requires: %name = %EVR

%description plugin-browser
This package contains the plugin for integrated web-based overlays
(browser source) and browser docks in %name using the Chromium
Embedded Framework (CEF).
%endif

%package -n libobs
Summary: Open Broadcaster Software Studio libraries
Group: Video

%description -n libobs
Library files for Open Broadcaster Software.

%package -n libobs-devel
Summary: Development files for %name
Group: Development/C
Requires: libobs = %EVR

%description -n libobs-devel
Development files for %name.

%prep
%setup -a1 -a2
rmdir plugins/obs-websocket
mv obs-websocket-%websocket_version plugins/obs-websocket
rmdir plugins/obs-browser
mv obs-browser-%browser_version plugins/obs-browser
%autopatch -p1

%ifarch %e2k
# someone added this poorly written code to upstream
sed -i '/MATCHES "e2k"/c if(false)' cmake/Modules/CompilerConfig.cmake
%add_optflags -DSIMDE_ARCH_AMD64=1000 -mno-sse4.2
%endif
# rpmlint reports E: hardcoded-library-path
# replace OBS_MULTIARCH_SUFFIX by LIB_SUFFIX
#sed -i 's|OBS_MULTIARCH_SUFFIX|LIB_SUFFIX|g' cmake/Modules/ObsHelpers.cmake

# remove -Werror flag to mitigate FTBFS with ffmpeg 5.1
#sed -e 's|-Werror-implicit-function-declaration||g' -i cmake/Modules/CompilerConfig.cmake
#sed -e '/-Werror/d' -i cmake/Modules/CompilerConfig.cmake

# Removing unused third-party deps
rm -rv deps/w32-pthreads

# Remove unneeded EGL/KHR files
rm -rv deps/glad/include/{EGL,KHR}
sed -e 's|include/EGL/eglplatform.h||g' -i deps/glad/CMakeLists.txt

# disable unusable qsv plugin
mv plugins/obs-qsv11/CMakeLists.txt plugins/obs-qsv11/CMakeLists.txt.disabled
touch plugins/obs-qsv11/CMakeLists.txt

# Allow dependencies exported with the NOCONFIG configuration.
sed -i '/^[[:space:]]*None$/a\    NOCONFIG' \
    cmake/common/bootstrap.cmake

%build
%if_with browser
# Stage the CEF SDK from libcef-devel the way OBS FindCEF expects it:
# include/, Release/libcef.so and a wrapper library built from libcef_dll/.
cef_root=$PWD/cef-root
cef_library=$(readlink -e %_libdir/libcef.so)
cef_runtime_dir=$(dirname "$cef_library")
rm -rf "$cef_root"
cp -a %_datadir/cef "$cef_root"
rm -f "$cef_root/Release"
mkdir "$cef_root/Release"
ln -s "$cef_library" "$cef_root/Release/libcef.so"
cmake -S "$cef_root" -B "$cef_root/build" -G Ninja -DCMAKE_BUILD_TYPE=Release
ninja -C "$cef_root/build" libcef_dll_wrapper
%endif

%add_optflags -I%_sourcedir/%name-%version/libobs
%cmake \
	-DCMAKE_BUILD_TYPE=RelWithDebInfo \
	-DOBS_VERSION_OVERRIDE=%version \
	-DCMAKE_COMPILE_WARNING_AS_ERROR=OFF \
	-GNinja \
	-DOBS_COMPILE_DEPRECATION_AS_WARNING=ON \
%if_with browser
	-DENABLE_BROWSER=ON \
	-DCEF_ROOT_DIR="$cef_root" \
	-DOBS_SYSTEM_CEF_DIR="$cef_runtime_dir" \
	-DOBS_BROWSER_NO_SHARED_TEXTURE=ON \
%else
	-DENABLE_BROWSER=OFF \
%endif
	-DENABLE_WEBRTC=ON \
	-DENABLE_NEW_MPEGTS_OUTPUT=OFF \
	-DENABLE_AJA=OFF \
	-DENABLE_JACK=ON \
	-DENABLE_LIBFDK=ON \
%ifarch %luajit_arches
	-DENABLE_SCRIPTING_LUA=ON \
%else
	-DENABLE_SCRIPTING_LUA=OFF \
%endif
	-DOpenGL_GL_PREFERENCE=GLVND

%cmake_build

%install
%cmake_install

%files
%doc COPYING README.rst
%_bindir/*
%_datadir/obs/*
%exclude %_datadir/obs/libobs/
%if_with browser
%exclude %_datadir/obs/obs-modules/core/obs-browser/
%endif
%_desktopdir/*.desktop
%_iconsdir/hicolor/*/apps/*.*
%_libdir/obs-scripting/
%_libdir/obs-modules/
%if_with browser
%exclude %_libdir/obs-modules/core/obs-browser*
%endif
%_datadir/metainfo/*

%if_with browser
%files plugin-browser
%_libdir/obs-modules/core/obs-browser.so
%_libdir/obs-modules/core/obs-browser-page
%_datadir/obs/obs-modules/core/obs-browser/
%endif

%files -n libobs
%dir %_datadir/obs
%_datadir/obs/libobs/
%_libdir/*.so.*
%_libdir/libobs-scripting.so

%files -n libobs-devel
%_includedir/obs/
%_libdir/*.so
%exclude %_libdir/libobs-scripting.so
%_libdir/cmake/libobs/
%_libdir/cmake/obs-frontend-api/
%_libdir/cmake/obs-websocket-api/
%_libdir/pkgconfig/libobs.pc
%_libdir/pkgconfig/obs-frontend-api.pc

%changelog
* Sun Dec 06 2026 Ajrat Makhmutov <rauty@altlinux.org> 33.0.3-alt2
- Fix FTBFS with CEF 158: use the installed CEF library symlink
  to locate the matching library and browser resources.

* Tue Dec 01 2026 Evgeniy Serov <scala@altlinux.org> 33.0.3-alt1
- New version 33.0.3.

* Mon Nov 30 2026 Evgeniy Serov <scala@altlinux.org> 33.0.2-alt1
- New version 33.0.2.
- Update browser to 2.27.6.
- Require the browser plugin when enabled (Closes: 61664).

* Wed Nov 18 2026 Mikhail Tergoev <fidel@altlinux.org> 33.0.1-alt2
- Build obs-studio-plugin-browser subpackage with system CEF (Closes: 47109).

* Tue Nov 03 2026 Evgeniy Serov <scala@altlinux.org> 33.0.1-alt1
- New version 33.0.1.
- Update websocket to 5.7.6.
- Build with VST support.

* Wed Sep 02 2026 Evgeniy Serov <scala@altlinux.org> 32.2.2-alt1
- New version 32.2.2.
- Update websocket to 5.7.4.
- Update upstream/remotes.

* Fri Apr 24 2026 Anton Midyukov <antohami@altlinux.org> 32.1.2-alt1
- New version 32.1.2.

* Sun Apr 05 2026 Anton Midyukov <antohami@altlinux.org> 32.1.1-alt1
- New version 32.1.1.
- Update websocket to 5.7.3.

* Mon Mar 09 2026 Anton Midyukov <antohami@altlinux.org> 32.1.0-alt1
- New version 32.1.0.
- Enable webrtc plugin.

* Sun Feb 08 2026 Anton Midyukov <antohami@altlinux.org> 32.0.4-alt2
- Cherry-pick upstream commit "frontend: Cleanup Qt GuiPrivate linkage" for
  build with qt6 >= 6.10.

* Sat Dec 27 2025 Anton Midyukov <antohami@altlinux.org> 32.0.4-alt1
- New version 32.0.4.

* Sun Aug 24 2025 Anton Midyukov <antohami@altlinux.org> 31.1.2-alt2
- update obs-websocket to 5.6.2

* Sun Jul 27 2025 Anton Midyukov <antohami@altlinux.org> 31.1.2-alt1
- new version (31.1.2) with rpmgs script

* Thu Jul 10 2025 Anton Midyukov <antohami@altlinux.org> 31.1.0-alt1
- new version (31.1.0) with rpmgs script

* Tue Apr 01 2025 Anton Midyukov <antohami@altlinux.org> 31.0.3-alt1
- new version (31.0.3) with rpmgs script
- add dependency on pipewire (Closes: 53023)

* Mon Mar 10 2025 Anton Midyukov <antohami@altlinux.org> 31.0.2-alt1
- new version (31.0.2) with rpmgs script

* Mon Mar 3 2025 Anton Midyukov <antohami@altlinux.org> 31.0.1-alt1
- New version 31.0.1.

* Sun Nov 03 2024 Anton Midyukov <antohami@altlinux.org> 30.2.3-alt2
- add patch for build with gcc14 on 32 bit arches

* Wed Sep 04 2024 Sergey V Turchin <zerg@altlinux.org> 30.2.3-alt1.1
- NMU: fix build requires

* Tue Sep 03 2024 Anton Midyukov <antohami@altlinux.org> 30.2.3-alt1
- New version 30.2.3.

* Wed Aug 28 2024 Anton Midyukov <antohami@altlinux.org> 30.1.2-alt2
- rebuild with libmbedtls-compat-devel (Closes: 51229)

* Sat Apr 20 2024 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 30.1.2-alt1.1
- Fixed build for Elbrus.

* Tue Apr 09 2024 Anton Midyukov <antohami@altlinux.org> 30.1.2-alt1
- New version 30.1.2.

* Tue Mar 26 2024 Anton Midyukov <antohami@altlinux.org> 30.1.1-alt1
- New version 30.1.1.

* Wed Mar 13 2024 Anton Midyukov <antohami@altlinux.org> 30.1.0-alt1
- New version 30.1.0.

* Mon Dec 25 2023 Anton Midyukov <antohami@altlinux.org> 30.0.2-alt1
- New version 30.0.2.

* Sun Nov 26 2023 Anton Midyukov <antohami@altlinux.org> 30.0.0-alt1
- New version 30.0.0.

* Sun Oct 01 2023 Alexey Sheplyakov <asheplyakov@altlinux.org> 29.1.3-alt6
- explicitly disabled lua scripting on architectures where
  luajit is not available. Fixes FTBFS on LoongArch.

* Sat Sep 09 2023 Anton Midyukov <antohami@altlinux.org> 29.1.3-alt5
- update BR for build with ffmpeg-6.0

* Wed Aug 30 2023 Anton Midyukov <antohami@altlinux.org> 29.1.3-alt4
- update BR

* Tue Aug 29 2023 Anton Midyukov <antohami@altlinux.org> 29.1.3-alt3
- Requires: qt6-svg (See: ALT bug 47318)

* Tue Aug 22 2023 Anton Midyukov <antohami@altlinux.org> 29.1.3-alt2
- rebuild with qt6

* Thu Aug 17 2023 Nazarov Denis <nenderus@altlinux.org> 29.0.0-alt1.1
- Build with mbedTLS 2.28.4

* Tue Aug 15 2023 Anton Midyukov <antohami@altlinux.org> 29.1.3-alt1
- New version 29.1.3.

* Wed May 10 2023 Anton Midyukov <antohami@altlinux.org> 29.1.0-alt1
- new version 29.1.0
- include plugin packages and obs-studio-base in obs-studio package
- ENABLE_LIBFDK=ON, OpenGL_GL_PREFERENCE=GLVND

* Sun Jan 08 2023 Anton Midyukov <antohami@altlinux.org> 29.0.0-alt1
- new version 29.0.0

* Tue Nov 01 2022 Anton Midyukov <antohami@altlinux.org> 28.1.0-alt1
- new version 28.1.0

* Tue Oct 11 2022 Anton Midyukov <antohami@altlinux.org> 28.0.3-alt1
- new version 28.0.3
- new subpackage plugin-pipewire
- obs-studio: remove Requires: %name-plugin-jack

* Tue May 24 2022 Vladimir D. Seleznev <vseleznv@altlinux.org> 27.2.4-alt2
- NMU: Fixed certificate bundle path (Closes: 42827).

* Tue Apr 19 2022 Evgeny Sinelnikov <sin@altlinux.org> 27.2.4-alt1
- new version 27.2.4
- build with rtmps support

* Tue Mar 08 2022 Anton Midyukov <antohami@altlinux.org> 27.2.3-alt1
- new version 27.2.3

* Sat Oct 02 2021 Anton Midyukov <antohami@altlinux.org> 27.1.1-alt1
- new version 27.1.1

* Sun Jun 27 2021 Anton Midyukov <antohami@altlinux.org> 27.0.1-alt2
- fix build on ppc64le

* Sun Jun 27 2021 Anton Midyukov <antohami@altlinux.org> 27.0.1-alt1
- new version 27.0.1

* Mon Apr 26 2021 Anton Midyukov <antohami@altlinux.org> 26.1.2-alt1
- new version 26.1.2

* Tue Dec 15 2020 Anton Midyukov <antohami@altlinux.org> 26.1.0-alt1
- new version 26.1.0

* Sat Oct 10 2020 Anton Midyukov <antohami@altlinux.org> 26.0.2-alt1
- new version 26.0.2

* Fri Oct 02 2020 Anton Midyukov <antohami@altlinux.org> 26.0.0-alt1
- new version 26.0.0
- basic plugins included in the package obs-studio-base
- allowed for all architectures
- avoid luajit where unavailable

* Sat Nov 10 2018 Anton Midyukov <antohami@altlinux.org> 22.0.2-alt1
- new version 22.0.2

* Tue Sep 25 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 21.1.1-alt2
- NMU: fixed build with Qt-5.11.

* Fri Jul 06 2018 Anton Midyukov <antohami@altlinux.org> 21.1.1-alt1
- new version 21.1.1

* Fri Oct 06 2017 Anton Midyukov <antohami@altlinux.org> 20.0.1-alt1
- new version 20.0.1

* Wed Jul 12 2017 Anton Midyukov <antohami@altlinux.org> 19.0.3-alt1
- Initial build for ALT Linux Sisyphus (Closes: 30989).
