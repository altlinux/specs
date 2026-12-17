%define commit_id 3c0cd50d09e268004a9b83702692760da415e3e4

%def_enable internal_absl

# Dynamic build is not supported by upstream
%def_enable static

%def_enable pipewire

Name: libowt-tg
Version: 4.3.0.17
Release: alt1

Summary: Open WebRTC Toolkit with Telegram desktop patches

License: Apache-2.0 and BSD-2-Clause
Group: System/Libraries
Url: https://github.com/desktop-app/tg_owt

# Source-url: https://github.com/desktop-app/tg_owt/archive/%commit_id.zip
Source: %name-%version.tar

# Source1-url: https://github.com/cisco/libsrtp/archive/refs/tags/v2.8.3.tar.gz
Source1: %name-libsrtp-%version.tar

# Source2-url: https://github.com/abseil/abseil-cpp/archive/refs/tags/20240722.0.tar.gz
Source2: %name-abseil-cpp-%version.tar

# Source3-url: https://github.com/cisco/sframe/archive/6a37f061f4eda0c6594c91ecf99b5ff498c8c124.zip
Source3: %name-sframe-%version.tar

Patch1: 0011-cmake-external.cmake-add-link_libyuv-function.patch
Patch2: 0012-cmake-libwebrtcbuild.cmake-add-tg_owt-libyuv-only-if.patch
Patch3: 0013-CMakeLists.txt-use-external-libyuv.patch
Patch4: 0004-use-system-openssl-ca-store.patch
Patch5: 0014-vp9-frame-buffer-span-lvalue.patch

Patch2000: %name-e2k.patch

BuildRequires(pre): rpm-macros-cmake

BuildRequires: yasm
BuildRequires: libXtst-devel libXcomposite-devel libXdamage-devel libXrender-devel libXrandr-devel
BuildRequires: libavformat-devel libswresample-devel libswscale-devel
BuildRequires: libjpeg-devel libopus-devel libpulseaudio-devel libalsa-devel
BuildRequires: libssl-devel
BuildRequires: libprotobuf-devel protobuf-compiler
BuildRequires: libgio-devel
BuildRequires: libXdmcp-devel

%if_disabled internal_absl
BuildRequires: libabseil-cpp-devel >= 20211102.0
%endif
BuildRequires: libopenh264-devel
#BuildRequires: libusrsctp-devel
BuildRequires: libvpx-devel >= 1.10.0
%if_enabled pipewire
BuildRequires: pipewire-libs-devel
%endif
#BuildRequires: libsrtp2-devel >= 2.5.0
BuildRequires: libyuv-devel >= 0.0.1874
BuildRequires: libcrc32c-devel

# TODO remove epoxy
BuildRequires: libgbm-devel libdrm-devel libepoxy-devel

# Just disable noise (cmake TODO https://gitlab.kitware.com/cmake/cmake/-/issues/18158):
# Package 'libpcre', required by 'glib-2.0', not found
# Package libpcre was not found in the pkg-config search path.
BuildRequires: libpcre-devel
# Just to disable noise like Package 'libffi', required by 'gobject-2.0', not found
BuildRequires: libffi-devel

BuildRequires: gcc-c++ rpm-build-cmake ninja-build

# TODO: enable logging and debugging
#add_optflags -DRTC_DISABLE_LOGGING=1

%if_disabled static
%add_optflags -fPIC
%endif

#if_enabled static
%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}
#endif
%global optflags_lto -ffat-lto-objects
%add_optflags -ffat-lto-objects

# https://github.com/desktop-app/tg_owt/issues/106
# NDEBUG or DCHECK_ALWAYS_ON enable RTC_DCHECK_ON
%add_optflags -DNDEBUG

%ifarch %ix86
%add_optflags -msse2 -mfpmath=sse
# verify-elf: ERROR: ./usr/lib/libtg_owt.so.0.0.0: TEXTREL entry found: 0x0000000
%set_verify_elf_method textrel=relaxed
%endif

%description
Open WebRTC Toolkit with Telegram desktop patches.

WebRTC is an open source project that enables web browsers with Real-Time
Communications (RTC) capabilities via simple Javascript APIs. The WebRTC
components have been optimized to best serve this purpose.
WebRTC implements the W3C's proposal for video conferencing on the web.

%package devel
Summary: Open WebRTC Toolkit library and header files
Group: Development/C++
%if_disabled static
Requires: %name = %EVR
%endif
Requires: libjpeg-devel libopus-devel
Requires: libvpx-devel
Requires: libyuv-devel
#Requires: libsrtp2-devel


%description devel
%name-devel contains the libraries and header files needed to
develop programs which make use of %name.

%prep
%setup -a1 -a2 -a3
%patch1 -p2
%patch2 -p2
%patch3 -p2
%patch4 -p1
%patch5 -p1
%ifarch %e2k
%patch2000 -p2
sed -i 's/~Result() = default;//' src/modules/congestion_controller/goog_cc/loss_based_bwe_v2.h
sed -i 's/_thread()){this}/_thread())=rtc::WeakPtrFactory<DataChannelController>{this}/' src/pc/data_channel_controller.h
%endif

# TODO (used in cmake checks):
#rm -rv src/third_party/libyuv
#rm -rv src/third_party/crc32c
rm -v cmake/libyuv.cmake
rm -rfv src/base/android/

# stop using direct path lib libyuv headers (TODO: move to the libyuv patch?)
find -type f -name "*.cc" | xargs subst 's|third_party/libyuv/include/||'
# stop using embedded srtp2
#find -type f -name "*.h" | xargs subst 's|third_party/libsrtp/crypto/include/|srtp2/|'
#find -type f -name "*.h" | xargs subst 's|third_party/libsrtp/include/|srtp2/|'
#find -type f -name "*.cc" | xargs subst 's|third_party/libsrtp/include/|srtp2/|'

# not used, pulls in excessive deps
sed -i '/absl\/strings\/cord.cc/d' cmake/libabsl.cmake

%build
%cmake_insource \
          -DCMAKE_BUILD_TYPE=RelWithDebInfo \
          -DBUILD_SHARED_LIBS:BOOL=OFF \
          -DTG_OWT_PACKAGED_BUILD:BOOL=ON \
          -DCMAKE_POSITION_INDEPENDENT_CODE:BOOL=ON \
          -DTG_OWT_USE_PROTOBUF:BOOL=ON \
          -DTG_OWT_USE_SYSTEM_SSL_ROOT_CERTS:BOOL=ON \
%if_enabled pipewire
          -DTG_OWT_USE_PIPEWIRE:BOOL=ON \
%else
          -DTG_OWT_USE_PIPEWIRE:BOOL=OFF \
%endif
          %nil
%make_build VERBOSE=1

%install
%makeinstall_std
rm -rv %buildroot%_includedir/tg_owt/sdk/{objc,android}/

%if_disabled internal_absl
rm -rv %buildroot%_includedir/tg_owt/third_party/abseil-cpp/
%endif

rm -rv %buildroot%_includedir/tg_owt/third_party/{pffft,rnnoise}

%if_disabled static
%files
%_libdir/libtg_owt.so.*
%endif

%files devel
%_includedir/tg_owt/
%if_disabled static
%_libdir/libtg_owt.so
%else
%_libdir/libtg_owt.a
%endif
%_libdir/cmake/tg_owt/

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.17-alt1
- new version (4.3.0.17)
- build from git 3c0cd50d09e268004a9b83702692760da415e3e4
- include the SFrame submodule source (BSD-2-Clause)
- use libsrtp 2.8.3 for the Cryptex API
- fix span argument compatibility with current Abseil
- stop removing nonexistent libcrc32c cmake file
- added BuildRequires: libXdmcp-devel for xdmcp.pc

* Thu Nov 12 2026 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.16-alt1
- build from git c309069c2e70 with security fixes:
  + desktop capture bounds on resolution changes
  + NetEq crossfade clamping, FEC mask check of wrapped packets
  + UniqueTimestampCounter overflow, remote simulcast layer limit
  + bundled root CAs updated, compromised eMudhra CAs distrusted
- drop the GCC 16 build fix (applied upstream)

* Wed Nov 11 2026 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.15-alt3
- fix build with GCC 16.

* Sun Oct 25 2026 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.15-alt2
- backport system OpenSSL CA trust support from tg_owt PR #181.
- replaced BuildRequires: cmake with rpm-build-cmake.

* Thu May 21 2026 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.15-alt1
- build from git 89df288dd6ba (fix build with gcc 15: missing cstring include)

* Thu Mar 05 2026 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.14-alt1
- build from git d888bc3f79b4 (fix build with PipeWire >= 1.5.81)

* Mon Jan 20 2025 Arseniy Romenskiy <romenskiy@altlinux.org> 4.3.0.13-alt1
- build from git 5c5c71258777d0196dbb3a09cc37d2f56ead28ab
- and abseil-cpp-20250814.1 libsrtp-2.7.0
- Update patch 0012-cmake-libwebrtcbuild.
- Pipewire support for Wayland is enabled (ALT bug 48406).

* Mon Jan 20 2025 Michael Shigorin <mike@altlinux.org> 4.3.0.12-alt2
- E2K: lcc 1.29.06 ftbfs workaround (ilyakurdyukov@)

* Sun Dec 08 2024 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.12-alt1
- new version 4.3.0.12 (with rpmrb script)

* Sat Dec 30 2023 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.11-alt1
- build from git afd9d5d31798d3eacf9ed6c30601e91d0f1e4d60

* Wed Aug 02 2023 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.10-alt6
- remove Obsoletes: %name from devel subpackage (ALT bug 47099)

* Wed Aug 02 2023 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.10-alt5
- new version (4.3.0.10) with rpmgs script
- build from git a45d8b8f0a99bd0e5118dda1dc4a8b7b3ad5dcfd
- build without pipewire support (possible crash source)
- build static only lib
- drop out embedded crc32c
- pack third party libsrtp2, abseil-cpp 
- build with embedded abseil-cpp
- build with -DNDEBUG

* Thu Apr 27 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 4.3.0.7-alt2
- rebuilt on all arches

* Wed Jun 15 2022 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.7-alt1
- new version (4.3.0.7) with rpmgs script
- build from git 10d5f4bf77333ef6b43516f90d2ce13273255f41
- removed BR: usrsctp
- pack third party crc32c

* Sun Apr 10 2022 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.6-alt1
- new version (4.3.0.6) with rpmgs script
- build from git 1fe5e68d999e0bf88d0128ad813438726732f6e0
- remove third_party headers from includedir
- stop build for aarch64 (due strange linking issues with abseil-cpp)

* Fri Sep 17 2021 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 4.3.0.5-alt4
- added patch for Elbrus

* Thu Jul 08 2021 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.5-alt3
- don't pack symlink

* Sun Jul 04 2021 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.5-alt2
- build with external libyuv, libvpx, libusrsctp, libopenh264

* Sun Jun 27 2021 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.5-alt1
- new version (4.3.0.5) with rpmgs script
- build from git f03ef05abf665437649a4f71886db1343590e862

* Mon Feb 01 2021 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.4-alt1
- new version (4.3.0.4) with rpmgs script
- build from git be23804afce3bb2e80a1d57a7c1318c71b82b7de
- build with bundled libyuv ad890067f661dc747a975bc55ba3767fe30d4452
- build with bundled libvpx 5b63f0f821e94f8072eb483014cfc33b05978bb9

* Sat Dec 05 2020 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.3-alt3
- build from git 75ac66937341d8a9207375aaee79b4bdc500146c
- build shared lib

* Sun Nov 01 2020 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.3-alt2
- fix build

* Fri Oct 30 2020 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.3-alt1
- build from git 1d4f7d74ff1a627db6e45682efd0e3b85738e426
- pack as usual static lib with cmake module

* Thu Sep 10 2020 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.2-alt1
- build from git ceef372ff87c1b6b9ab925cb30ccd00388f8fe73
- build with bundled libvpx

* Sat Sep 05 2020 Vitaly Lipatov <lav@altlinux.ru> 4.3.0.1-alt1
- build from git a4d3a58afda96b4e92426fb464f644205e07acae
- temp. exclude armh arch

* Sat Aug 22 2020 Vitaly Lipatov <lav@altlinux.ru> 4.3-alt1
- build OWT patched for Telegram Desktop
