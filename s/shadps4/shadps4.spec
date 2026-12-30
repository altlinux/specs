%define sirit_commit fc2b42d5e57ee2f638676c0c02f7fd71934b596a
%define tracy_commit 143a53d1985b8e52a7590a0daca30a0a7c653b42
%define zydis_commit 120e0e705f8e3b507dc49377ac2879979f0d545c
%define imgui_commit 7e1b65d26d52e9dd199d889c148c72184de647b4
%define discord_rpc_commit 19f66e6dcabb2268965f453db9e5774ede43238f
%define libatrac9_commit 946e05a9212976626a9f5e52f29c0a7202871f29
%define zarchive_commit 965b66c8d67b6b7e30fd63b3b75aa91a99ff303b
%define protobuf_commit 5917ee224a7e47383a78acc129628511fe210dff
%define abseil_version 20250512.1
%define libusb_commit d087ea86539ab1f1ec42faf86e2357e2fad126a6
%define hwinfo_commit 8660006e0ca4aae5dda7a29e585968b50b0273b7
%define miniz_version 3.1.0
%define aac_commit ee76460efbdb147e26d804c798949c23f174460b
%define spdlog_commit b8944a4bcd478ee03375c9c50dc8d6c741f43f7b
%define libressl_commit b0504086dbbc186724b0cc92e6ba1832c245de0b
%define imguifiledialog_commit 57a1c6a6d44bd99e844e3642d27851f6c065af62
%define minimp3_commit 7b590fdcfa5a79c033e76eacc05d0c3e4c79f536
%define pfr_commit fab357997bfc2585a23eada915149f0ca2dc4f61

Name: shadps4
Version: 0.22.5
Release: alt1

Summary: Sony PlayStation 4 emulator
License: GPL-2.0
Group: Emulators

Url: http://%name.net/
Vcs: https://github.com/%name-emu/shadPS4
Packager: Nazarov Denis <nenderus@altlinux.org>

ExclusiveArch: x86_64

# https://github.com/%name-emu/shadPS4/archive/%version/shadPS4-v.%version.tar.gz
Source0: shadPS4-v.%version.tar
# https://github.com/%name-emu/sirit/archive/%sirit_commit/sirit-%sirit_commit.tar.gz
Source1: sirit-%sirit_commit.tar
# https://github.com/%name-emu/tracy/archive/%tracy_commit/tracy-%tracy_commit.tar.gz
Source2: tracy-%tracy_commit.tar
# https://github.com/zyantific/zydis/archive/%zydis_commit/zydis-%zydis_commit.tar.gz
Source3: zydis-%zydis_commit.tar
# https://github.com/shadexternals/imgui/archive/%imgui_commit/imgui-%imgui_commit.tar.gz
Source4: imgui-%imgui_commit.tar
# https://github.com/%name-emu/ext-discord-rpc/archive/%discord_rpc_commit/ext-discord-rpc-%discord_rpc_commit.tar.gz
Source5: ext-discord-rpc-%discord_rpc_commit.tar
# https://github.com/%name-emu/ext-LibAtrac9/archive/%libatrac9_commit/ext-LibAtrac9-%libatrac9_commit.tar.gz
Source6: ext-LibAtrac9-%libatrac9_commit.tar
# https://github.com/shadexternals/libusb/archive/%libusb_commit/libusb-%libusb_commit.tar.gz
Source7: libusb-%libusb_commit.tar
# https://github.com/%name-emu/ext-hwinfo/archive/%hwinfo_commit/ext-hwinfo-%hwinfo_commit.tar.gz
Source8: ext-hwinfo-%hwinfo_commit.tar
# https://github.com/richgel999/miniz/archive/%miniz_version/miniz-%miniz_version.tar.gz
Source9: miniz-%miniz_version.tar
# https://android.googlesource.com/platform/external/aac/+archive/ee76460efbdb147e26d804c798949c23f174460b.tar.gz
Source10: aac-%aac_commit.tar
# https://github.com/gabime/spdlog/archive/%spdlog_commit/spdlog-%spdlog_commit.tar.gz
Source11: spdlog-%spdlog_commit.tar
# https://github.com/shadexternals/libressl/archive/%libressl_commit/libressl-%libressl_commit.tar.gz
Source12: libressl-%libressl_commit.tar
# https://github.com/shadexternals/ImGuiFileDialog/archive/%imguifiledialog_commit/ImGuiFileDialog-%imguifiledialog_commit.tar.gz
Source13: ImGuiFileDialog-%imguifiledialog_commit.tar
# https://github.com/lieff/minimp3/archive/%minimp3_commit/minimp3-%minimp3_commit.tar.gz
Source14: minimp3-%minimp3_commit.tar
# https://github.com/shadexternals/ZArchive/archive/%zarchive_commit/ZArchive-%zarchive_commit.tar.gz
Source15: ZArchive-%zarchive_commit.tar
# https://github.com/shadexternals/protobuf/archive/%protobuf_commit/protobuf-%protobuf_commit.tar.gz
Source16: protobuf-%protobuf_commit.tar
# https://github.com/abseil/abseil-cpp/archive/refs/tags/20250512.1/abseil-cpp-20250512.1.tar.gz
Source17: abseil-cpp-%abseil_version.tar
# https://github.com/boostorg/pfr/archive/%pfr_commit/pfr-%pfr_commit.tar.gz
Source18: pfr-%pfr_commit.tar

Patch1: magic-enum-010-compat.patch
Patch2: ime-keyboard-atomic-align.patch

BuildRequires: alt-os-release
BuildRequires: boost-asio-devel
BuildRequires: clang
BuildRequires: cli11-devel
BuildRequires: cmake
BuildRequires: glslang-devel
BuildRequires: libSDL3-devel
BuildRequires: libavcodec-devel
BuildRequires: libavfilter-devel
BuildRequires: libavformat-devel
BuildRequires: libavutil-devel
BuildRequires: libcpp-httplib-devel
BuildRequires: libfmt-devel
BuildRequires: libfreetype-devel
BuildRequires: libhalf-devel
BuildRequires: libmagic_enum-devel
BuildRequires: libminiupnpc-devel
BuildRequires: libnss-systemd
BuildRequires: libopenal-devel
BuildRequires: libpng-devel
BuildRequires: libpugixml-devel
BuildRequires: librobin-map-devel
BuildRequires: libspirv-tools-devel
BuildRequires: libssl-devel
BuildRequires: libstb-devel
BuildRequires: libstdc++-devel
BuildRequires: libswresample-devel
BuildRequires: libswscale-devel
BuildRequires: libtoml11-devel
BuildRequires: libudev-devel
BuildRequires: libuuid-devel
BuildRequires: libvulkan-memory-allocator-devel
BuildRequires: libxbyak-devel
BuildRequires: libxxhash-devel
BuildRequires: libzycore-devel
BuildRequires: lld
BuildRequires: llvm
BuildRequires: ninja-build
BuildRequires: nlohmann-json-devel
BuildRequires: rapidjson-devel
BuildRequires: renderdoc-devel
BuildRequires: spirv-headers
BuildRequires: zlib-devel
BuildRequires: libzstd-devel

%description
shadPS4 is an early PlayStation 4 emulator for Windows, Linux and macOS written in C++

%prep
%setup -n shadPS4-v.%version -b 1 -b 2 -b 3 -b 4 -b 5 -b 6 -b 7 -b 8 -b 9 -b 10 -b 11 -b 12 -b 13 -b 14 -b 15 -b 16 -b 17 -b 18
%patch1 -p1
%patch2 -p1

%__mv -Tf ../sirit-%sirit_commit externals/sirit
%__mv -Tf ../tracy-%tracy_commit externals/tracy
%__mv -Tf ../zydis-%zydis_commit externals/zydis
%__mv -Tf ../imgui-%imgui_commit externals/imgui
%__mv -Tf ../ext-discord-rpc-%discord_rpc_commit externals/discord-rpc
%__mv -Tf ../ext-LibAtrac9-%libatrac9_commit externals/LibAtrac9
%__mv -Tf ../libusb-%libusb_commit externals/libusb
%__mv -Tf ../ext-hwinfo-%hwinfo_commit externals/hwinfo
%__mv -Tf ../miniz-%miniz_version externals/miniz
%__mv -Tf ../aac-%aac_commit externals/aacdec/fdk-aac
%__mv -Tf ../spdlog-%spdlog_commit externals/spdlog
%__mv -Tf ../libressl-%libressl_commit externals/libressl
%__mv -Tf ../ImGuiFileDialog-%imguifiledialog_commit externals/ImGuiFileDialog
%__mv -Tf ../minimp3-%minimp3_commit externals/minimp3
%__mv -Tf ../ZArchive-%zarchive_commit externals/zarchive
%__mv -Tf ../protobuf-%protobuf_commit externals/protobuf
%__mv -Tf ../abseil-cpp-%abseil_version externals/abseil-cpp
%__mv -Tf ../pfr-%pfr_commit externals/boost-pfr

sed -i 's/find_package(glslang 15 CONFIG)/find_package(glslang CONFIG)/g' CMakeLists.txt
sed -i 's|find_package(zstd 1.5.6 CONFIG)|add_library(zstd::libzstd SHARED IMPORTED GLOBAL)\n    set_target_properties(zstd::libzstd PROPERTIES IMPORTED_LOCATION "%_libdir/libzstd.so" INTERFACE_INCLUDE_DIRECTORIES "%_includedir")|' CMakeLists.txt
sed -i '/target_include_directories(zarchive PRIVATE zstd\/lib)/d' externals/CMakeLists.txt
sed -i 's|target_include_directories(Cpp_Httplib INTERFACE cpp-httplib/)|target_include_directories(Cpp_Httplib INTERFACE "%_includedir")\ntarget_link_libraries(Cpp_Httplib INTERFACE cpp-httplib)|' externals/CMakeLists.txt

%build
export CC="clang"
export CXX="clang++"
export RANLIB="llvm-ranlib"
export AR="llvm-ar"
export NM="llvm-nm"
export LDFLAGS="-fuse-ld=lld $LDFLAGS"

%add_optflags -DFMT_DEPRECATED_HEAVY_CORE

%cmake \
	-DCMAKE_BUILD_TYPE:STRING=RelWithDebInfo \
	-DENABLE_SYSTEM_LIBRARIES:BOOL=TRUE \
	-DENABLE_UPDATER:BOOL=FALSE \
	-DSIRIT_USE_SYSTEM_SPIRV_HEADERS:BOOL=TRUE \
	-GNinja \
	-Wno-dev
%cmake_build

%install
%cmake_install
%__install -Dm644 src/dist/net.%name.shadPS4.desktop %buildroot%_desktopdir/net.%name.shadPS4.desktop
%__install -Dm644 src/dist/net.%name.shadPS4.svg %buildroot%_iconsdir/hicolor/scalable/apps/net.%name.shadPS4.svg
# GUI удалён из ядра апстримом (0.12.5+): меню запускается в Big Picture Mode
%__sed -i 's|^Exec=shadps4$|Exec=shadps4 -b|' %buildroot%_desktopdir/net.%name.shadPS4.desktop

%files
%doc CONTRIBUTING.md README.md
%_bindir/%name
%_desktopdir/net.%name.shadPS4.desktop
%_iconsdir/hicolor/scalable/apps/net.%name.shadPS4.svg

%changelog
* Wed Dec 30 2026 Nazarov Denis <nenderus@altlinux.org> 0.22.5-alt1
- Version 0.22.5
- Fix build with clang: force 4-byte alignment of ImeKeyboardUse

* Thu Dec 24 2026 Nazarov Denis <nenderus@altlinux.org> 0.22.0-alt1
- Version 0.22.0

* Wed Dec 02 2026 Nazarov Denis <nenderus@altlinux.org> 0.21.0-alt3
- Add desktop file and icon

* Sat Nov 28 2026 Nazarov Denis <nenderus@altlinux.org> 0.21.0-alt2
- Fix build with magic_enum 0.10.0

* Fri Oct 30 2026 Nazarov Denis <nenderus@altlinux.org> 0.21.0-alt1
- Version 0.21.0

* Wed Oct 14 2026 Nazarov Denis <nenderus@altlinux.org> 0.20.0-alt1
- Version 0.20.0

* Sat Oct 03 2026 Nazarov Denis <nenderus@altlinux.org> 0.19.0-alt1
- Version 0.19.0

* Tue Aug 18 2026 Nazarov Denis <nenderus@altlinux.org> 0.18.0-alt1
- Version 0.18.0

* Fri Jul 31 2026 Nazarov Denis <nenderus@altlinux.org> 0.17.0-alt1
- Version 0.17.0

* Thu Jun 04 2026 Nazarov Denis <nenderus@altlinux.org> 0.16.0-alt1
- Version 0.16.0

* Tue Mar 17 2026 Nazarov Denis <nenderus@altlinux.org> 0.15.0-alt1
- Version 0.15.0

* Sat Feb 07 2026 Nazarov Denis <nenderus@altlinux.org> 0.14.0-alt1
- Version 0.14.0

* Sat Jan 24 2026 Nazarov Denis <nenderus@altlinux.org> 0.13.0-alt1.1
- Fix FTBFS

* Wed Dec 24 2025 Nazarov Denis <nenderus@altlinux.org> 0.13.0-alt1
- Version 0.13.0

* Sat Nov 08 2025 Nazarov Denis <nenderus@altlinux.org> 0.12.5-alt1
- Version 0.12.5

* Fri Oct 31 2025 Nazarov Denis <nenderus@altlinux.org> 0.12.0-alt1
- Version 0.12.0

* Thu Oct 23 2025 Nazarov Denis <nenderus@altlinux.org> 0.11.0-alt1.2
- Fix build with Glslang 16

* Tue Sep 30 2025 Nazarov Denis <nenderus@altlinux.org> 0.11.0-alt1.1
- Fix build with fmt 12

* Thu Sep 18 2025 Nazarov Denis <nenderus@altlinux.org> 0.11.0-alt1
- Version 0.11.0

* Wed Aug 13 2025 Nazarov Denis <nenderus@altlinux.org> 0.10.0-alt3
- Build with system Vulkan headers

* Fri Jul 11 2025 Nazarov Denis <nenderus@altlinux.org> 0.10.0-alt2
- Build with system magic_enum

* Mon Jul 07 2025 Nazarov Denis <nenderus@altlinux.org> 0.10.0-alt1
- Version 0.10.0

* Sat May 24 2025 Nazarov Denis <nenderus@altlinux.org> 0.9.0-alt1
- Version 0.9.0

* Mon May 05 2025 Nazarov Denis <nenderus@altlinux.org> 0.8.0-alt2
- Add pach to restore PKG support

* Sat Apr 26 2025 Nazarov Denis <nenderus@altlinux.org> 0.8.0-alt1
- Version 0.8.0

* Wed Mar 26 2025 Nazarov Denis <nenderus@altlinux.org> 0.7.0-alt1
- Version 0.7.0

* Wed Feb 19 2025 Nazarov Denis <nenderus@altlinux.org> 0.6.0-alt1.1
- Fix FTBFS

* Tue Feb 04 2025 Nazarov Denis <nenderus@altlinux.org> 0.6.0-alt1
- Version 0.6.0

* Sun Jan 26 2025 Nazarov Denis <nenderus@altlinux.org> 0.5.0-alt2
- Build with system SDL3

* Sat Dec 28 2024 Nazarov Denis <nenderus@altlinux.org> 0.5.0-alt1
- Version 0.5.0

* Sun Dec 15 2024 Nazarov Denis <nenderus@altlinux.org> 0.4.0-alt2
- Build with Glslang 15 (ALT #52431)

* Sat Nov 02 2024 Nazarov Denis <nenderus@altlinux.org> 0.4.0-alt1
- Version 0.4.0

* Tue Sep 24 2024 Nazarov Denis <nenderus@altlinux.org> 0.3.0-alt1
- Version 0.3.0

* Fri Aug 23 2024 Nazarov Denis <nenderus@altlinux.org> 0.2.0-alt2
- Build only Qt version
- Pack desktop and icon files

* Fri Aug 16 2024 Nazarov Denis <nenderus@altlinux.org> 0.2.0-alt1
- Version 0.2.0

* Sat Jul 13 2024 Nazarov Denis <nenderus@altlinux.org> 0.1.0-alt2
- Improve Qt build

* Sat Jul 13 2024 Nazarov Denis <nenderus@altlinux.org> 0.1.0-alt1
- Initial build for ALT Linux
