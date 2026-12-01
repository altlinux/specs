%define optflags_lto %nil

%define git_ver 20681
%define git_commit 999876cf23b3d20f0670eaf032a50b447ce6f903

%define asmjit_commit 416f7356967c1f66784dc1580fe157f9406d8bff
%define yaml_cpp_commit 51a5d623e3fde1f58829a56ba910f1cb33596222
%define soundtouch_commit a0fba77b6f9cfbdb71f8bbec58b6ac4e5e3b1097
%define fusion_version 1.3.3
%define gamemode_version 1.8.2
%define protobuf_version 33.4

Name: rpcs3
Version: 0.0.44
Release: alt1

Summary: PS3 emulator/debugger
License: GPLv2
Group: Emulators

Url: https://%name.net/
Vcs: https://github.com/RPCS3/%name
Packager: Nazarov Denis <nenderus@altlinux.org>

ExclusiveArch: x86_64 aarch64

# https://github.com/RPCS3/%name/archive/v%version/%name-%version.tar.gz
Source0: %name-%version.tar
# https://github.com/RPCS3/asmjit/archive/%asmjit_commit/asmjit-%asmjit_commit.tar.gz
Source1: asmjit-%asmjit_commit.tar
# https://github.com/RPCS3/yaml-cpp/archive/%yaml_cpp_commit/yaml-cpp-%yaml_cpp_commit.tar.gz
Source2: yaml-cpp-%yaml_cpp_commit.tar
# https://github.com/RPCS3/soundtouch/archive/%soundtouch_commit/soundtouch-%soundtouch_commit.tar.gz
Source3: soundtouch-%soundtouch_commit.tar
# https://github.com/xioTechnologies/Fusion/archive/v%fusion_version/Fusion-%fusion_version.tar.gz
Source4: Fusion-%fusion_version.tar
# https://github.com/FeralInteractive/gamemode/archive/%gamemode_version/gamemode-%gamemode_version.tar.gz
Source5: gamemode-%gamemode_version.tar
# https://github.com/protocolbuffers/protobuf/archive/v%protobuf_version/protobuf-%protobuf_version.tar.gz
Source6: protobuf-%protobuf_version.tar

BuildRequires: /proc
BuildRequires: glslang-devel
BuildRequires: glslc
BuildRequires: libGLEW-devel
BuildRequires: libSDL3-devel
BuildRequires: libabseil-cpp-devel
BuildRequires: libcubeb-devel
BuildRequires: libcurl-devel
BuildRequires: libedit-devel
BuildRequires: libevdev-devel
BuildRequires: libfaudio-devel
BuildRequires: libffi-devel
BuildRequires: libhidapi-devel
BuildRequires: libminiupnpc-devel
BuildRequires: libopenal-devel
BuildRequires: libpng-devel
BuildRequires: libpugixml-devel
BuildRequires: librtmidi-devel
BuildRequires: libspirv-tools-devel
BuildRequires: libstb-devel
BuildRequires: libudev-devel
BuildRequires: libusb-devel
BuildRequires: libvulkan-devel
BuildRequires: libvulkan-memory-allocator-devel
BuildRequires: libwayland-cursor-devel
BuildRequires: libwayland-egl-devel
BuildRequires: libwayland-server-devel
BuildRequires: libwolfssl-devel
BuildRequires: libxkbcommon-x11-devel
BuildRequires: libxml2-devel
BuildRequires: libzstd-devel
BuildRequires: llvm-devel
BuildRequires: openxr-devel
BuildRequires: qt6-multimedia-devel
BuildRequires: qt6-svg-devel
BuildRequires: xml-utils
BuildRequires: zlib-devel

%description
The world's first free and open-source PlayStation 3 emulator/debugger, written in C++ for Windows and Linux.

%prep
%setup -b 1 -b 2 -b 3 -b 4 -b 5 -b 6

%__mv -Tf ../asmjit-%asmjit_commit 3rdparty/asmjit/asmjit
%__mv -Tf ../yaml-cpp-%yaml_cpp_commit 3rdparty/yaml-cpp/yaml-cpp
%__mv -Tf ../soundtouch-%soundtouch_commit 3rdparty/SoundTouch/soundtouch
%__mv -Tf ../Fusion-%fusion_version 3rdparty/fusion/fusion
%__mv -Tf ../gamemode-%gamemode_version 3rdparty/feralinteractive/feralinteractive
%__mv -Tf ../protobuf-%protobuf_version 3rdparty/protobuf/protobuf

#Generate Version Strings
GIT_VERSION=$(echo %git_ver)
GIT_COMMIT=$(echo %git_commit)

echo "// This is a generated file.

#define RPCS3_GIT_VERSION \"$GIT_VERSION-${GIT_COMMIT:0:8}\"
#define RPCS3_GIT_BRANCH \"master\"
#define RPCS3_GIT_FULL_BRANCH \"RPCS3/rpcs3/master\"

// If you don't want this file to update/recompile, change to 1.
#define RPCS3_GIT_VERSION_NO_UPDATE 1
" > %name/git-version.h

# Fix miniupnpc version
sed -e 's|miniupnpc>=2.3.3|miniupnpc>=2.2.4|' -i 3rdparty/miniupnp/CMakeLists.txt

%build
%add_optflags -I%_includedir/stb

%cmake \
	-DCMAKE_BUILD_TYPE:STRING=RelWithDebInfo \
	-DUSE_NATIVE_INSTRUCTIONS:BOOL=OFF \
	-DUSE_SYSTEM_CUBEB:BOOL=ON \
	-DUSE_SYSTEM_FAUDIO:BOOL=ON \
	-DUSE_SYSTEM_FFMPEG:BOOL=ON \
	-DUSE_SYSTEM_FLATBUFFERS:BOOL=ON \
	-DUSE_SYSTEM_GLSLANG:BOOL=ON \
	-DUSE_SYSTEM_HIDAPI:BOOL=ON \
	-DUSE_SYSTEM_LIBPNG:BOOL=ON \
	-DUSE_SYSTEM_LIBUSB:BOOL=ON \
	-DUSE_SYSTEM_MINIUPNPC:BOOL=ON \
	-DUSE_SYSTEM_OPENXR:BOOL=ON \
	-DUSE_SYSTEM_PUGIXML:BOOL=ON \
	-DUSE_SYSTEM_RTMIDI:BOOL=ON \
	-DUSE_SYSTEM_VULKAN_MEMORY_ALLOCATOR:BOOL=ON \
	-DUSE_SYSTEM_WOLFSSL:BOOL=ON \
	-DUSE_SYSTEM_ZSTD:BOOL=ON \
	-DLLVM_DIR:PATH=$(llvm-config --cmakedir) \
	-GNinja \
	-Wno-dev

%cmake_build

%install
%cmake_install

%__rm -rf %buildroot%_datadir/%name/{git,test}

%files
%doc LICENSE README.md
%_bindir/%name
%_desktopdir/%name.desktop
%_liconsdir/%name.png
%_iconsdir/hicolor/scalable/apps/%name.svg
%_datadir/%name
%_datadir/metainfo/%name.metainfo.xml

%changelog
* Tue Dec 01 2026 Nazarov Denis <nenderus@altlinux.org> 0.0.44-alt1
- Version 0.0.44
- Use system OpenXR loader
- Drop obsolete OpenCV dependency

* Thu Oct 01 2026 Nazarov Denis <nenderus@altlinux.org> 0.0.43-alt1
- Version 0.0.43
- Update Fusion to 1.3.3

* Fri Aug 01 2026 Nazarov Denis <nenderus@altlinux.org> 0.0.42-alt1
- Version 0.0.42
- Update Fusion to 1.3.2
- Add xkbcommon-x11 dependency

* Thu Jun 04 2026 Nazarov Denis <nenderus@altlinux.org> 0.0.41-alt1
- Version 0.0.41

* Tue Mar 17 2026 Nazarov Denis <nenderus@altlinux.org> 0.0.40-alt2
- Fix miniupnpc version

* Tue Mar 03 2026 Nazarov Denis <nenderus@altlinux.org> 0.0.40-alt1
- Version 0.0.40

* Sat Jan 24 2026 Nazarov Denis <nenderus@altlinux.org> 0.0.39-alt1.1
- Fix FTBFS

* Sat Jan 03 2026 Nazarov Denis <nenderus@altlinux.org> 0.0.39-alt1
- Version 0.0.39

* Wed Oct 01 2025 Nazarov Denis <nenderus@altlinux.org> 0.0.38-alt1
- Version 0.0.38

* Mon Jun 02 2025 Nazarov Denis <nenderus@altlinux.org> 0.0.37-alt1
- Version 0.0.37

* Mon Mar 31 2025 Nazarov Denis <nenderus@altlinux.org> 0.0.36-alt1
- Version 0.0.36

* Sat Mar 01 2025 Nazarov Denis <nenderus@altlinux.org> 0.0.35-alt1
- Version 0.0.35

* Sat Nov 02 2024 Nazarov Denis <nenderus@altlinux.org> 0.0.34-alt1
- Version 0.0.34

* Sun Sep 01 2024 Nazarov Denis <nenderus@altlinux.org> 0.0.33-alt1
- Version 0.0.33

* Fri Jul 26 2024 Nazarov Denis <nenderus@altlinux.org> 0.0.32-alt2.1
- Fix FTBFS

* Sat May 04 2024 Nazarov Denis <nenderus@altlinux.org> 0.0.32-alt2
- Build with current LLVM
- Update build requires

* Wed May 01 2024 Nazarov Denis <nenderus@altlinux.org> 0.0.32-alt1
- Version 0.0.32

* Fri Mar 29 2024 Nazarov Denis <nenderus@altlinux.org> 0.0.31-alt2
- Fix build with wolfSSL 5.7.0

* Tue Mar 05 2024 Nazarov Denis <nenderus@altlinux.org> 0.0.31-alt1
- Version 0.0.31

* Wed Jan 03 2024 Nazarov Denis <nenderus@altlinux.org> 0.0.30-alt1
- Version 0.0.30

* Wed Aug 30 2023 Nazarov Denis <nenderus@altlinux.org> 0.0.29-alt1.2
- Fix FTBFS

* Sat Aug 19 2023 Nazarov Denis <nenderus@altlinux.org> 0.0.29-alt1.1
- Fix FTBFS

* Mon Jul 31 2023 Nazarov Denis <nenderus@altlinux.org> 0.0.29-alt1
- Version 0.0.29

* Mon Jun 05 2023 Nazarov Denis <nenderus@altlinux.org> 0.0.28-alt2
- Build with system LLVM

* Sat Jun 03 2023 Nazarov Denis <nenderus@altlinux.org> 0.0.28-alt1
- Version 0.0.28

* Thu Mar 02 2023 Nazarov Denis <nenderus@altlinux.org> 0.0.27-alt1
- Version 0.0.27

* Sun Jan 08 2023 Nazarov Denis <nenderus@altlinux.org> 0.0.26-alt1
- Version 0.0.26

* Wed Nov 02 2022 Nazarov Denis <nenderus@altlinux.org> 0.0.25-alt1
- Version 0.0.25

* Thu Sep 01 2022 Nazarov Denis <nenderus@altlinux.org> 0.0.24-alt1
- Version 0.0.24

* Sat Jul 02 2022 Nazarov Denis <nenderus@altlinux.org> 0.0.23-alt1
- Version 0.0.23

* Sun May 01 2022 Nazarov Denis <nenderus@altlinux.org> 0.0.22-alt1
- Version 0.0.22
- Build with Clang
- Build on AArch64

* Wed Mar 02 2022 Nazarov Denis <nenderus@altlinux.org> 0.0.21-alt1
- Version 0.0.21
- Build with GCC

* Mon Jan 10 2022 Nazarov Denis <nenderus@altlinux.org> 0.0.20-alt2
- Set ALTWRAP_LLVM_VERSION to select correct LLVM version
- Fix BR
- Build with ninja

* Mon Jan 03 2022 Nazarov Denis <nenderus@altlinux.org> 0.0.20-alt1
- Version 0.0.20

* Mon Nov 01 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.19-alt1
- Version 0.0.19

* Wed Sep 01 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.18-alt1
- Version 0.0.18

* Wed Aug 25 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.17-alt4
- Disable LTO

* Thu Jul 08 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.17-alt3
- Build with system wolfssl

* Wed Jul 07 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.17-alt2
- Build with system flatbuffers, pugixml and xxhash

* Thu Jul 01 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.17-alt1
- Version 0.0.17

* Sat May 01 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.16-alt1
- Version 0.0.16

* Mon Mar 01 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.15-alt1
- Version 0.0.15

* Mon Feb 15 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.14-alt5
- Build with clang

* Thu Feb 11 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.14-alt4
- Build with python3-module-Pygments

* Thu Feb 11 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.14-alt3
- Remove qt5 required version patch

* Thu Feb 04 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.14-alt2
- Build with system libusb

* Sat Jan 09 2021 Nazarov Denis <nenderus@altlinux.org> 0.0.14-alt1
- Version 0.0.14

* Wed Nov 04 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.13-alt2
- Update build and build requires

* Mon Nov 02 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.13-alt1
- Version 0.0.13

* Tue Sep 01 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.12-alt1
- Version 0.0.12

* Sat Aug 29 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.11.10801-alt1
- Version 0.0.11.10801

* Mon Aug 24 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.11.10773-alt1
- Version 0.0.11.10773

* Fri Aug 21 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.11.10768-alt1
- Version 0.0.11.10768

* Wed Aug 19 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.11.10765-alt1
- Version 0.0.11.10765

* Mon Aug 17 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.11-alt1
- Version 0.0.11

* Sat Aug 01 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.8-alt5
- Use precompiled headers

* Tue Jun 23 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.8-alt4
- Remove dirs not related to %name package

* Mon Jun 22 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.8-alt3
- Don't find git package
- Remove more deprecated VK_DYNAMIC_STATE_RANGE_SIZE usage

* Sat Jan 04 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.8-alt2
- Update glslang to 7.13.3496

* Fri Jan 03 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.8-alt1.1
- build with python3
- don't gzip sources

* Thu Jan 02 2020 Nazarov Denis <nenderus@altlinux.org> 0.0.8-alt1
- Version 0.0.8

* Thu Dec 26 2019 Sergey V Turchin <zerg@altlinux.org> 0.0.7.9212-alt1.1
- build with python3
- don't gzip sources

* Tue Dec 24 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.9250-alt1
- Version 0.0.7.9250

* Sat Dec 07 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.9212-alt1
- Version 0.0.7-9212

* Wed Nov 27 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.9180-alt1
- Version 0.0.7.9180

* Fri Nov 15 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.9135-alt1
- Version 0.0.7.9135

* Tue Nov 12 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.9123-alt1
- Version 0.0.7.9123

* Mon Nov 11 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.9122-alt1
- Version 0.0.7.9122
- Remove GSL package
- Add span package in 3rdparty

* Sat Nov 09 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.9095-alt1
- Version 0.0.7.9095

* Fri Nov 08 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.9086-alt1
- Version 0.0.7.9086
- Change commits to version on 3rdparty packages (if possible)

* Sun Nov 03 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.9061-alt1
- Version 0.0.7.9061
- Add FAudio in 3rdparty
- Update build requires

* Thu Oct 31 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.9053-alt1
- Version 0.0.7.9053

* Wed Oct 23 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.8990-alt1
- Version 0.0.7.8990
- Update LLVM to 9836c29

* Mon Oct 21 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.8963-alt1
- Version 0.0.7.8963

* Sat Oct 19 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.8935-alt1
- Version 0.0.7.8935

* Tue Oct 15 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.8896-alt1
- Version 0.0.7.8896

* Mon Oct 14 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.8886-alt1
- Version 0.0.7.8886

* Sun Oct 13 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.8871-alt1
- Version 0.0.7.8871

* Sat Oct 12 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.7.8862-alt1
- Version 0.0.7.8862
- Update asmjit to fc251c9
- Update glslang to c11e315
- Update libusb to 7cfa00e

* Wed May 22 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.6.8156-alt1
- Version 0.0.6.8156

* Tue May 21 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.6.8152-alt1
- Version 0.0.6.8152
- Fix post-install unowned files

* Mon May 20 2019 Nazarov Denis <nenderus@altlinux.org> 0.0.6.8147-alt1
- Initial build for ALT Linux

