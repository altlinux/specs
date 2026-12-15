%define _unpackaged_files_terminate_build 1
%def_with ffmpeg
%def_with x264
%def_without directfb
%def_with gss
# Conflicts with openssl
%def_without mbedtls
%def_with SDL
%def_without uwac
%define sover 3
%define oname freerdp

Name: freerdp%sover
Version: 3.34.2
Release: alt1

Group: Networking/Remote access
Summary: Remote Desktop Protocol functionality
License: Apache-2.0
URL: http://www.freerdp.com

ExcludeArch: armh

Source: %oname-%version.tar
Source1: freerdp-server.service
Source2: freerdp-login.sh
Source3: freerdp-logout.sh
Source4: freerdp.sysconfig
Source5: freerdp-server.pam
Source6: locker.sh
Source7: freerdp-locker.service
Source8: freerdp-locker.timer

Patch0: freerdp-alt-pam-check.patch
Patch1: freerdp-alt-connection-scripts.patch
Patch2: freerdp-alt-use-pam-module-freerdp-server.patch

Requires: xfreerdp%sover = %EVR
Requires: wlfreerdp%sover = %EVR

BuildRequires(pre): cmake
BuildRequires(pre): rpm-build-ninja
BuildRequires: gcc-c++
BuildRequires: extra-cmake-modules
BuildRequires: docbook-style-xsl git-core xmlto libpcre-devel
BuildRequires: pkgconfig(alsa)
BuildRequires: pkgconfig(libpcsclite)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(openssl)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-cursor)
BuildRequires: pkgconfig(wayland-scanner)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xcursor)
BuildRequires: pkgconfig(xdamage)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(xtst)
BuildRequires: pkgconfig(xi)
BuildRequires: pkgconfig(xinerama)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(xkbfile)
BuildRequires: pkgconfig(xrandr)
BuildRequires: pkgconfig(xv)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires: pkgconfig(libpulse)
%{?_with_directfb:BuildRequires: pkgconfig(directfb)}
BuildRequires: libcups-devel libjpeg-devel zlib-devel
%{?_with_ffmpeg:BuildRequires: libavcodec-devel libavutil-devel libswresample-devel}
%{?_with_x264:BuildRequires: libx264-devel}
BuildRequires: libkrb5-devel
BuildRequires: wayland-devel
%if_with mbedtls
BuildRequires: libmbedtls-compat-devel
%endif
BuildRequires: libgsm-devel
BuildRequires: liblame-devel
BuildRequires: libfaad-devel
BuildRequires: libfaac-devel
BuildRequires: libsoxr-devel
BuildRequires: libffi-devel
BuildRequires: liborc-devel
BuildRequires: libicu-devel
BuildRequires: libcairo-devel
BuildRequires: libpixman-devel
BuildRequires: libexpat-devel
BuildRequires: libXdmcp-devel
BuildRequires: bzlib-devel
BuildRequires: libuuid-devel
BuildRequires: libudev-devel
BuildRequires: libusb-devel
BuildRequires: libpam-devel
BuildRequires: libdbus-glib-devel
BuildRequires: patchelf
%if_with SDL
BuildRequires: libSDL2-devel
BuildRequires: libSDL2_ttf-devel
BuildRequires: libwebkit2gtk-devel
%endif
BuildRequires: libcjson-devel
BuildRequires: libfuse3-devel
BuildRequires: libopenh264-devel
BuildRequires: libpkcs11-helper-devel
BuildRequires: libswscale-devel
BuildRequires: liburiparser-devel
BuildRequires: libjansson-devel
BuildRequires: libjson-c-devel
BuildRequires: libcbor-devel
BuildRequires: libfido2-devel

%description
freerdp implements Remote Desktop Protocol (RDP), used in a number of Microsoft
products. Rdesktop analog.

This is metapackage.

%package -n xfreerdp%sover
Summary: Remote Desktop Protocol client
Group: Networking/Remote access
Requires: lib%name = %EVR
Conflicts: xfreerdp
Conflicts: libfreerdp

%description -n xfreerdp%sover
xfreerdp is a client for Remote Desktop Protocol (RDP), used in a number of
Microsoft products.

This package contains X11 UI.

%package -n dfreerdp%sover
Summary: Remote Desktop Protocol client
Group: Networking/Remote access
Requires: lib%name = %EVR
Conflicts: dfreerdp

%description -n dfreerdp%sover
dfbfreerdp is a client for Remote Desktop Protocol (RDP), used in a number of
Microsoft products.

This package contains DirectFB UI.

%package -n wlfreerdp%sover
Summary: Remote Desktop Protocol client
Group: Networking/Remote access
Requires: lib%name = %EVR
Conflicts: wlfreerdp

%description -n wlfreerdp%sover
wlfreerdp is a client for Remote Desktop Protocol (RDP), used in a number of
Microsoft products.

This package contains Wayland UI.

%package -n lib%name
Summary: Core libraries implementing the RDP protocol
Group: System/Libraries

%description -n lib%name
libfreerdp can be embedded in applications.

%package -n lib%name-server
Summary: Remote Desktop Viewer server library
Group: System/Libraries

%description -n lib%name-server
FreeRDP is a client-side implementation of the Remote Desktop Protocol (RDP)
following the Microsoft Open Specifications. This package provides the shared
libraries used by the server.

%package -n libwinpr%sover
Summary: Windows Portable Runtime
Group: System/Libraries

%description -n libwinpr%sover
WinPR provides API compatibility for applications targeting non-Windows
environments. When on Windows, the original native API is being used instead of
the equivalent WinPR implementation, without having to modify the code using it.

%package -n libwinpr%sover-devel
Summary: Windows Portable Runtime development files
Group: Development/C
Requires: libwinpr%sover = %EVR

%description -n libwinpr%sover-devel
The libwinpr-devel package contains libraries and header files for
developing applications that use libwinpr.

%package -n libuwac%sover
Summary: Use wayland as a client
Group: System/Libraries

%description -n libuwac%sover
Remote Desktop Toolkit library. Contains the libuwac libraries.

%package -n libuwac%sover-devel
Summary: Remote Desktop Toolkit libuwac development files
Group: Development/C
Requires: libuwac%sover = %EVR

%description -n libuwac%sover-devel
The libuwac-devel package contains libraries and header files for
developing applications that use libuwac.

%package -n librdtk%sover
Summary: Use wayland as a client
Group: System/Libraries

%description -n librdtk%sover
Remote Desktop Toolkit library. Contains the librdtk libraries.

%package -n librdtk%sover-devel
Summary: Remote Desktop Toolkit librdtk development files
Group: Development/C
Requires: librdtk%sover = %EVR

%description -n librdtk%sover-devel
The librdtk-devel package contains libraries and header files for
developing applications that use librdtk.

%package -n lib%name-devel
Summary: Libraries and header files for embedding and extending freerdp
Group: Development/C
Requires: lib%name = %EVR

%description -n lib%name-devel
Header files and unversioned libraries for libfreerdp.

%package -n %name-server
Summary: Server support for %{name}
Group: Networking/Remote access
Requires: lib%name = %EVR
Requires: lib%name-server = %EVR
Conflicts: freerdp-server

%description -n %name-server
The %{name}-server package contains servers which can export a desktop via
the RDP protocol.

%prep
%setup -n %oname-%version
%patch0 -p1
%patch1 -p1
%patch2 -p1

%build
%cmake \
  -GNinja \
  -DBUILD_TESTING=OFF \
  -DPKG_CONFIG_RELOCATABLE=OFF \
  -DWINPR_HAVE_AIO_H=1 \
  -DWINPR_HAVE_EXECINFO_BACKTRACE=1 \
  -DWINPR_HAVE_EXECINFO_BACKTRACE_SYMBOLS=1 \
  -DWINPR_HAVE_EXECINFO_BACKTRACE_SYMBOLS_FD=1 \
  -DWINPR_HAVE_EXECINFO_HEADER=1 \
  -DWINPR_HAVE_FCNTL_H=1 \
  -DWINPR_HAVE_GETLOGIN_R=1 \
  -DWINPR_HAVE_GETPWUID_R=1 \
  -DWINPR_HAVE_INTTYPES_H=1 \
  -DWINPR_HAVE_POLL_H=1 \
  -DWINPR_HAVE_PTHREAD_MUTEX_TIMEDLOCK_LIB=1 \
  -DWINPR_HAVE_PTHREAD_MUTEX_TIMEDLOCK_LIBS= \
  -DWINPR_HAVE_PTHREAD_MUTEX_TIMEDLOCK_SYMBOL=1 \
  -DWINPR_HAVE_STDBOOL_H=1 \
  -DWINPR_HAVE_STDINT_H=1 \
  -DWINPR_HAVE_STRERROR_R=1 \
  -DWINPR_HAVE_STRNDUP=1 \
  -DWINPR_HAVE_SYSLOG_H=1 \
  -DWINPR_HAVE_SYS_EVENTFD_H=1 \
  -DWINPR_HAVE_SYS_FILIO_H= \
  -DWINPR_HAVE_SYS_SELECT_H=1 \
  -DWINPR_HAVE_SYS_SOCKIO_H= \
  -DWINPR_HAVE_SYS_TIMERFD_H=1 \
  -DWINPR_HAVE_TM_GMTOFF=1 \
  -DWINPR_HAVE_UNISTD_H=1 \
  -DWINPR_HAVE_UNWIND_H=1 \
  -DWITH_ABSOLUTE_PLUGIN_LOAD_PATHS=ON \
  -DWITH_ADD_PLUGIN_TO_RPATH=OFF \
  -DWITH_AVX2=ON \
  -DWITH_AVX2_AVAILABLE=1 \
  -DWITH_BINARY_VERSIONING=OFF \
  -DWITH_CCACHE=ON \
  -DWITH_CHANNELS=ON \
  -DWITH_CJSON_REQUIRED=OFF \
  -DWITH_CLANG_FORMAT=ON \
  -DWITH_CLIENT=ON \
  -DWITH_CLIENT_AVAILABLE=1 \
  -DWITH_CLIENT_CHANNELS=ON \
  -DWITH_CLIENT_CHANNELS_AVAILABLE=1 \
  -DWITH_CLIENT_COMMON=ON \
  -DWITH_CLIENT_INTERFACE=OFF \
  -DWITH_CLIENT_SDL=ON \
  -DWITH_CLIENT_SDL2=ON \
  -DWITH_CLIENT_SDL3=OFF \
  -DWITH_CLIENT_SDL_AVAILABLE=1 \
  -DWITH_CLIENT_SDL_VERSIONED=OFF \
  -DWITH_CUPS=ON \
  -DWITH_DEBUG_ALL=OFF \
  -DWITH_DEBUG_CAPABILITIES=OFF \
  -DWITH_DEBUG_CERTIFICATE=OFF \
  -DWITH_DEBUG_CHANNELS=OFF \
  -DWITH_DEBUG_CLIPRDR=OFF \
  -DWITH_DEBUG_CODECS=OFF \
  -DWITH_DEBUG_DVC=OFF \
  -DWITH_DEBUG_EVENTS=OFF \
  -DWITH_DEBUG_KBD=OFF \
  -DWITH_DEBUG_LICENSE=OFF \
  -DWITH_DEBUG_MUTEX=OFF \
  -DWITH_DEBUG_NEGO=OFF \
  -DWITH_DEBUG_NLA=OFF \
  -DWITH_DEBUG_NTLM=OFF \
  -DWITH_DEBUG_RAIL=OFF \
  -DWITH_DEBUG_RDP=OFF \
  -DWITH_DEBUG_RDPDR=OFF \
  -DWITH_DEBUG_RDPEI=OFF \
  -DWITH_DEBUG_RDPGFX=OFF \
  -DWITH_DEBUG_REDIR=OFF \
  -DWITH_DEBUG_RFX=OFF \
  -DWITH_DEBUG_RINGBUFFER=OFF \
  -DWITH_DEBUG_SCARD=OFF \
  -DWITH_DEBUG_SCHANNEL=OFF \
  -DWITH_DEBUG_SDL_EVENTS=OFF \
  -DWITH_DEBUG_SDL_KBD_EVENTS=OFF \
  -DWITH_DEBUG_SND=OFF \
  -DWITH_DEBUG_SVC=OFF \
  -DWITH_DEBUG_SYMBOLS=OFF \
  -DWITH_DEBUG_THREADS=OFF \
  -DWITH_DEBUG_TIMEZONE=OFF \
  -DWITH_DEBUG_TRANSPORT=OFF \
  -DWITH_DEBUG_TSG=OFF \
  -DWITH_DEBUG_TSMF=OFF \
  -DWITH_DEBUG_TSMF_AVAILABLE=0 \
  -DWITH_DEBUG_URBDRC=OFF \
  -DWITH_DEBUG_WND=OFF \
  -DWITH_DEBUG_X11=OFF \
  -DWITH_DEBUG_X11_LOCAL_MOVESIZE=OFF \
  -DWITH_DEBUG_XV=OFF \
  -DWITH_DIRECTFB=OFF \
  -DWITH_DOCUMENTATION=OFF \
  -DWITH_DSP_EXPERIMENTAL=OFF \
  -DWITH_DSP_FFMPEG=ON \
  -DWITH_DSP_FFMPEG_AVAILABLE=1 \
  -DWITH_EVENTFD_READ_WRITE=1 \
  -DWITH_FDK_AAC=OFF \
  -DWITH_FFMPEG=ON \
  -DWITH_FREERDP_DEPRECATED=OFF \
  -DWITH_FREERDP_DEPRECATED_COMMANDLINE=OFF \
  -DWITH_FULL_CONFIG_PATH=OFF \
  -DWITH_FUSE=ON \
  -DWITH_GFX_FRAME_DUMP=OFF \
  -DWITH_GFX_H264=ON \
  -DWITH_GPROF=OFF \
  -DWITH_GSTREAMER_1_0=ON \
  -DWITH_ICU=ON \
  -DWITH_INTERNAL_MD4=OFF \
  -DWITH_INTERNAL_MD5=OFF \
  -DWITH_INTERNAL_RC4=OFF \
  -DWITH_IPP=OFF \
  -DWITH_JPEG=ON \
  -DWITH_JSONC_REQUIRED=OFF \
  -DWITH_JSON_DISABLED=OFF \
  -DWITH_KEYBOARD_LAYOUT_FROM_FILE=OFF \
  -DWITH_KRB5=ON \
  -DWITH_KRB5_NO_NTLM_FALLBACK=OFF \
  -DWITH_LIBRARY_VERSIONING=ON \
  -DWITH_LIBRESSL=OFF \
  -DWITH_LODEPNG=OFF \
  -DWITH_MACAUDIO=OFF \
  -DWITH_MACAUDIO_AVAILABLE=0 \
  -DWITH_MANPAGES=ON \
  -DWITH_MBEDTLS=OFF \
  -DWITH_NATIVE_SSPI=OFF \
  -DWITH_NEON=OFF \
  -DWITH_OPENCL=OFF \
  -DWITH_OPENH264_LOADING=OFF \
  -DWITH_OPENSSL=ON \
  -DWITH_OPUS=ON \
  -DWITH_OSS=ON \
  -DWITH_PCSC=ON \
  -DWITH_PKCS11=ON \
  -DWITH_PLATFORM_SERVER=ON \
  -DWITH_POLL=ON \
  -DWITH_PROFILER=OFF \
  -DWITH_PROXY=ON \
  -DWITH_PROXY_APP=ON \
  -DWITH_PROXY_EMULATE_SMARTCARD=OFF \
  -DWITH_PROXY_MODULES=ON \
  -DWITH_PULSE=ON \
  -DWITH_RDTK=ON \
  -DWITH_SAMPLE=ON \
  -DWITH_SANITIZE_ADDRESS=OFF \
  -DWITH_SANITIZE_ADDRESS_AVAILABLE=1 \
  -DWITH_SANITIZE_MEMORY=OFF \
  -DWITH_SANITIZE_MEMORY_AVAILABLE=1 \
  -DWITH_SANITIZE_THREAD=OFF \
  -DWITH_SANITIZE_THREAD_AVAILABLE=1 \
  -DWITH_SDL_IMAGE_DIALOGS=OFF \
  -DWITH_SDL_LINK_SHARED=ON \
  -DWITH_SERVER=ON \
  -DWITH_SERVER_CHANNELS=ON \
  -DWITH_SERVER_INTERFACE=ON \
  -DWITH_SHADOW=ON \
  -DWITH_SHADOW_MAC=ON \
  -DWITH_SHADOW_X11=ON \
  -DWITH_SMARTCARD_EMULATE=ON \
  -DWITH_SMARTCARD_INSPECT=OFF \
  -DWITH_SMARTCARD_PCSC=ON \
%ifarch x86_64 %e2k
  -DWITH_SSE2=ON \
%else
  -DWITH_SSE2=OFF \
%endif
%ifarch armh
  -DARM_FP_ABI=hard \
  -DWITH_NEON=OFF \
%endif
  -DWITH_SWSCALE=ON \
  -DWITH_SYSTEMD=ON \
  -DWITH_THIRD_PARTY=OFF \
  -DWITH_TIMEZONE_COMPILED=ON \
  -DWITH_TIMEZONE_FROM_FILE=OFF \
  -DWITH_TIMEZONE_ICU=OFF \
  -DWITH_UNICODE_BUILTIN=OFF \
  -DWITH_VAAPI=O \
%if_without uwac
  -DUWAC_FORCE_STATIC_BUILD=ON \
%endif
  -DCHANNEL_URBDRC=ON \
  -DCHANNEL_URBDRC_CLIENT=ON \
  -DCHANNEL_RDP2TCP=ON \
  -DCHANNEL_RDP2TCP_CLIENT=ON \
  -DCHANNEL_RDPECAM=ON \
  -DCHANNEL_RDPECAM_CLIENT=ON \
  -DCHANNEL_RDPEAR=ON \
  -DCHANNEL_RDPEAR_CLIENT=ON \
  -DCHANNEL_RDPEWA=ON \
  -DCHANNEL_RDPEWA_CLIENT=ON \
  -DCHANNEL_SSHAGENT=ON \
  -DCHANNEL_SSHAGENT_CLIENT=ON \
  -DWITH_CAIRO=ON \
%ifarch %e2k
  -DCMAKE_C_FLAGS_RELEASE="-O%_optlevel -DNDEBUG"
%endif


%ninja_build -C "%_cmake__builddir"

%install
%ninja_install -C "%_cmake__builddir"

rm -f %buildroot%_libdir/*.a \
      %buildroot%_libdir/freerdp/*.a

%ifnarch %e2k
# Set rpath to %_libdir/freerdp3 for freerdp-proxy executable
# (NB: patchelf damages e2k binaries but is unneeded as of 3.16.0)
patchelf --set-rpath %_libdir/freerdp3 %buildroot%_bindir/freerdp-proxy
%endif

# Install services and timers
install -Dpm0644 %SOURCE1 %buildroot%_libexecdir/systemd/user/freerdp-server.service
install -Dpm0644 %SOURCE7 %buildroot%_libexecdir/systemd/user/freerdp-locker.service
install -Dpm0644 %SOURCE8 %buildroot%_libexecdir/systemd/user/freerdp-locker.timer

# Remove sample server
rm -f %buildroot%_bindir/sfreerdp*

# Remove icons
rm -rf %buildroot%_datadir/FreeRDP/images/test_*.*

%if_with SDL
rm -f %buildroot%_bindir/sdl-freerdp %buildroot%_man1dir/sdl-freerdp.1*
%endif

# Install connection scripts
install -Dpm0755 %SOURCE2 %buildroot%_sysconfdir/freerdp/freerdp-login.sh
install -Dpm0755 %SOURCE3 %buildroot%_sysconfdir/freerdp/freerdp-logout.sh
install -Dpm0755 %SOURCE6 %buildroot%_sysconfdir/freerdp/freerdp-locker.sh

# Install default configuration for freerdp-server.service
install -Dpm0644 %SOURCE4 %buildroot%_sysconfdir/sysconfig/freerdp-server

# Install PAM module
install -Dpm0644 %SOURCE5 %buildroot%_sysconfdir/pam.d/freerdp-server

%files
%_man7dir/freerdp*

%files -n xfreerdp%sover
%_bindir/xfreerdp
%_man1dir/xfreerdp*
%_bindir/winpr-*
%_man1dir/winpr-*
%_man7dir/wlog*

%files -n wlfreerdp%sover
%_bindir/wlfreerdp
%_man1dir/wlfreerdp*

%if_with directfb
%files -n dfreerdp%sover
%_bindir/dfreerdp
%endif

%files -n %name-server
%_bindir/freerdp-proxy
%config(noreplace) %_libexecdir/systemd/user/freerdp-server.service
%config(noreplace) %_libexecdir/systemd/user/freerdp-locker.service
%config(noreplace) %_libexecdir/systemd/user/freerdp-locker.timer
%config(noreplace) %attr(0755, root, root) %_sysconfdir/freerdp/freerdp-login.sh
%config(noreplace) %attr(0755, root, root) %_sysconfdir/freerdp/freerdp-logout.sh
%config(noreplace) %attr(0755, root, root) %_sysconfdir/freerdp/freerdp-locker.sh
%config(noreplace) %_sysconfdir/sysconfig/freerdp-server
%config(noreplace) %_sysconfdir/pam.d/freerdp-server
%attr(2711, root, chkpwd) %_bindir/freerdp-shadow-cli
%_man1dir/freerdp-shadow-cli.1*
%_man1dir/freerdp-proxy.1*
%_libdir/freerdp*/proxy

%files -n lib%name
%doc LICENSE README.md ChangeLog
%_libdir/lib%{oname}3.so.*
%_libdir/lib%{oname}-client3.so.*
%dir %_libdir/freerdp*

%files -n lib%name-server
%_libdir/lib%{oname}-server3.so.*
%_libdir/lib%{oname}-server-proxy3.so.*
%_libdir/lib%{oname}-shadow-subsystem3.so.*
%_libdir/lib%{oname}-shadow3.so.*

%files -n libwinpr%sover
%_libdir/libwinpr3.so.*
%_libdir/libwinpr-tools3.so.*

%files -n libwinpr%sover-devel
%_libdir/cmake/WinPR*
%_includedir/winpr*
%_libdir/libwinpr3.so
%_libdir/libwinpr-tools3.so
%_pkgconfigdir/winpr*.pc

%if_with uwac
%files -n libuwac%sover
%_libdir/libuwac0.so.*

%files -n libuwac%sover-devel
%_libdir/cmake/uwac*
%_includedir/uwac*
%_libdir/libuwac0.so
%_pkgconfigdir/uwac*.pc
%endif

%files -n librdtk%sover
%_libdir/librdtk0.so.*

%files -n librdtk%sover-devel
%_libdir/cmake/rdtk*
%_includedir/rdtk*
%_libdir/librdtk0.so
%_pkgconfigdir/rdtk*.pc

%files -n lib%name-devel
%_libdir/cmake/FreeRDP*
%_includedir/%{name}*
%_libdir/libfreerdp*.so
%_pkgconfigdir/freerdp*.pc

%changelog
* Tue Dec 15 2026 Andrey Cherepanov <cas@altlinux.org> 3.34.2-alt1
- New version.

* Thu Dec 03 2026 Andrey Cherepanov <cas@altlinux.org> 3.34.1-alt1
- New version.

* Sat Nov 14 2026 Andrey Cherepanov <cas@altlinux.org> 3.33.1-alt1
- New version (fixes: GHSA-x863-43r4-f7c2, GHSA-m33m-4qxh-hq76,
  GHSA-52rf-pppx-qm55, GHSA-3664-pr8r-3254, GHSA-rp99-f9qv-c446,
  GHSA-23fv-6wrf-5hfq, GHSA-f6v9-vx5q-vjpf, GHSA-m6hp-4798-x78x,
  GHSA-9c9j-2r7q-5gx2, GHSA-ch3p-5r9r-w86p, GHSA-76c4-7552-ffhv).

* Sat Nov 07 2026 Andrey Cherepanov <cas@altlinux.org> 3.33.0-alt1
- New version (fixes: GHSA-hhfh-fvm7-7w65, GHSA-pq35-c472-69w2,
  GHSA-v7hr-xh82-79p7, GHSA-9r9q-9r7p-4mr6, GHSA-76c4-7552-ffhv,
  GHSA-j5pq-cm28-qm6v, GHSA-2hm9-2h5q-x525, GHSA-hj6g-r86h-wrcg,
  GHSA-fw6x-h8gw-778w, GHSA-q8p6-8mmj-j4ph, GHSA-r664-f94r-rgg6,
  GHSA-4g67-jhpc-q5xp, GHSA-8m87-jj8p-2fqc).

* Sat Oct 17 2026 Andrey Cherepanov <cas@altlinux.org> 3.32.2-alt1
- New version (fixes: GHSA-4g67-jhpc-q5xp, GHSA-799q-hjgw-g55g,
  GHSA-cg4f-57hc-v7w7, GHSA-rrp5-666j-g6gp, GHSA-wg7g-gx9g-r96c,
  GHSA-f53w-3364-jr35, GHSA-66mr-7wc7-23vc, GHSA-hqf8-95c7-6r92,
  GHSA-8g9g-hqqp-fw69, GHSA-jq25-3374-4262, GHSA-7qw2-8h66-pvpw,
  GHSA-5j39-x36c-x9pm, GHSA-6p3w-fv52-cf24, GHSA-4qq4-qwxq-49m8,
  GHSA-x7w3-32ch-x2jq, GHSA-v3q2-qjvf-7rqw, GHSA-4vh4-3pc3-32p7,
  GHSA-x4x6-2hrm-hvq9, GHSA-8rjm-m7xg-mg6m, GHSA-xc85-4mqc-xgcx,
  GHSA-v85m-wg84-5ffh, GHSA-6wqx-rv3q-vcxp, GHSA-fg78-v8j5-8697,
  GHSA-983v-jp34-f3fm, GHSA-2557-79qc-6gfr, GHSA-xjhw-2r55-m95g,
  GHSA-m59q-wm7v-mp57, GHSA-x26g-fp9v-c2pg, GHSA-c426-ppvf-jpfg,
  GHSA-5qqp-5ffm-m3p9, GHSA-fqcj-rwww-2498, GHSA-r387-jjq3-87hv,
  GHSA-2c9x-4gr7-hrwx, GHSA-x8vp-ff7m-294g, GHSA-3pg4-5r42-wxvj,
  GHSA-qw7w-hhxq-763c, GHSA-w897-ffhv-5j7g, GHSA-3hf9-w6hr-hf9j,
  GHSA-j536-qc58-pmf8, GHSA-fqw6-jf2h-6fj6, GHSA-cx9c-q4jc-wm6c,
  GHSA-wffv-rjv2-h2x2, GHSA-jqf4-4p68-4p43, GHSA-q82v-5wjg-6h57,
  GHSA-m7xq-5f7v-hjvw).

* Fri Oct 02 2026 Andrey Cherepanov <cas@altlinux.org> 3.32.1-alt1
- New version (fixes: GHSA-9qqc-m43j-g4r2, GHSA-3m9q-g533-rqjq,
  GHSA-262p-h989-vmpv, GHSA-5xjc-c64q-m8r6, GHSA-f3vg-h45x-6wgf,
  GHSA-c49c-xm94-5qf3).

* Sat Sep 26 2026 Andrey Cherepanov <cas@altlinux.org> 3.32.0-alt1
- New version (fixes: GHSA-xq87-9rrm-6wqw, GHSA-3rvr-qvx8-rj23,
  GHSA-pvgq-84w2-93ph, GHSA-xm53-352c-57jw, GHSA-3mq5-xh88-9v62,
  GHSA-mqxv-c882-m8w9, GHSA-q6pp-28g8-xqjc, GHSA-jgw9-wqvx-j495,
  GHSA-5cgr-vmp8-fmvj, GHSA-m7g5-gw57-cwcr, GHSA-pjxv-5j98-cqx4,
  GHSA-pw4j-ff39-9vjm, GHSA-87v8-2gwr-ww9j, GHSA-h7fx-22wv-4cg8,
  GHSA-996j-34w6-5hgm, GHSA-52xc-5973-w5vv, GHSA-qjwp-c855-hc69,
  GHSA-4ww8-3vqm-jgcf, GHSA-96rv-gf42-7wq9, GHSA-9qr4-rgq4-jfp8,
  GHSA-cq4m-gwc5-w8rc, GHSA-q9p9-j22r-577p, GHSA-2jfv-j3wx-5cg4,
  GHSA-g8jw-gv54-r94p, GHSA-7vfc-chg9-q5r8, GHSA-f46f-pxh9-w2rh,
  GHSA-pg3f-chj4-mrw6, GHSA-f526-rq4j-5ch8, GHSA-8rpr-jjjg-5qv6,
  GHSA-cmgx-558f-vh67, GHSA-m998-cvfm-9444, GHSA-99p4-8j24-wvj4,
  GHSA-97pf-pwp3-2wrv, GHSA-27m7-gwhh-6hhf, GHSA-qpfh-m9w6-xf2x,
  GHSA-q56j-jjh6-38jf, GHSA-f554-v4xw-5j39, GHSA-chh2-527f-x255,
  GHSA-xf45-j844-588v, GHSA-qq23-mqmv-pc65, GHSA-jhxw-3hj9-9hqh,
  GHSA-h44v-39x6-9xvg, GHSA-6vjv-4hm3-6698, GHSA-c3rh-2hv6-7hf2,
  GHSA-jp2r-gm4v-wvq2, GHSA-gvq8-v2fm-ffxv, GHSA-jhv5-m83m-hxhq,
  GHSA-grvc-qhhp-7h6m, GHSA-26cc-wjh8-hjw6, GHSA-945c-qq5h-jqwp,
  GHSA-93g7-296p-j77j, GHSA-6rj3-rf6g-3vw5, GHSA-g4wg-67xq-8q53,
  GHSA-72qv-gcph-rfwf, GHSA-vqxm-9w7c-hvvx, GHSA-hxw3-57rq-3v4m,
  GHSA-f4pf-pgp4-f2r3, GHSA-4mpr-hmqx-83q8, GHSA-x7v7-9jp5-wqj2,
  GHSA-83g2-gf92-5c4g).

* Thu Sep 10 2026 Andrey Cherepanov <cas@altlinux.org> 3.31.1-alt1
- New version (fixes: GHSA-c5gr-hmqp-pwj4, GHSA-h5w2-q35j-443h,
  GHSA-m85m-3qxv-63h5, GHSA-r9pv-ffph-6gg6, GHSA-ffjr-p229-hpch,
  GHSA-4464-r7qj-pgrx, GHSA-2vf2-grvj-6g8x, GHSA-hg4r-vv53-vwf8,
  GHSA-57h7-vw2f-2f9x, GHSA-v649-94v2-p72q, GHSA-j5mq-3349-gwmm,
  GHSA-23pf-q83q-x45r, GHSA-pj8w-fh79-f438, GHSA-vccg-35r5-8jrf,
  GHSA-w9qg-g24r-77f6, GHSA-f5p6-88mh-59vg, GHSA-hw7p-5h2r-83gq,
  GHSA-r7jx-j9h7-j4xj, GHSA-6mpx-c8rj-whj5, GHSA-x7v6-xfx3-52j6,
  GHSA-9jcm-x588-gh26, GHSA-q65v-4w7q-hx3r).

* Sun Sep 06 2026 Andrey Cherepanov <cas@altlinux.org> 3.30.0-alt3
- Conflicted with libfreerdp on man page wlog.7 (ALT #60409).

* Wed Aug 05 2026 Andrey Cherepanov <cas@altlinux.org> 3.30.0-alt2
- Built with all channels and support for Opus and Cairo.

* Tue Jul 28 2026 Andrey Cherepanov <cas@altlinux.org> 3.30.0-alt1
- New version (fixes: GHSA-m37j-jcr2-8gcc, GHSA-vv64-95pc-vj9v,
  GHSA-rqgv-grx4-xm6x).

* Sat Jun 20 2026 Andrey Cherepanov <cas@altlinux.org> 3.27.1-alt1
- New version (fixes: CVE-2026-55191, CVE-2026-55192, CVE-2026-55193,
  CVE-2026-55194, CVE-2026-55648, CVE-2026-55827).

* Mon May 25 2026 Andrey Cherepanov <cas@altlinux.org> 3.26.0-alt1
- New version (fixes: CVE-2026-40254).

* Sun Apr 12 2026 Andrey Cherepanov <cas@altlinux.org> 3.24.2-alt1
- New version (fixes: CVE-2026-33995, CVE-2026-33987, CVE-2026-33986,
  CVE-2026-33985, CVE-2026-33984, CVE-2026-33983, CVE-2026-33982,
  CVE-2026-33977, CVE-2026-33952).

* Thu Mar 19 2026 Andrey Cherepanov <cas@altlinux.org> 3.24.1-alt1
- New version (fixes: CVE-2026-29774, CVE-2026-29775, CVE-2026-29776,
  CVE-2026-31806, CVE-2026-31883, CVE-2026-31884, CVE-2026-31885,
  CVE-2026-31897).

* Thu Feb 26 2026 Alexander Danilov <admsasha@altlinux.org> 3.23.0-alt1
- New version (fixes: CVE-2026-26965, CVE-2026-26955, CVE-2026-26271,
  CVE-2026-25997, CVE-2026-25959, CVE-2026-25955, CVE-2026-25954,
  CVE-2026-25953 CVE-2026-25952 CVE-2026-25942 CVE-2026-25941).

* Tue Feb 10 2026 Alexander Danilov <admsasha@altlinux.org> 3.22.0-alt1
- New version (fixes: CVE-2026-23948, CVE-2026-24491, CVE-2026-24675,
  CVE-2026-24676, CVE-2026-24677, CVE-2026-24678, CVE-2026-24679,
  CVE-2026-24680, CVE-2026-24681, CVE-2026-24682, CVE-2026-24683,
  CVE-2026-24684).

* Wed Jan 21 2026 Andrey Cherepanov <cas@altlinux.org> 3.21.0-alt1
- New version (fixes: CVE-2026-22851, CVE-2026-22852, CVE-2026-22853,
  CVE-2026-22854, CVE-2026-22855, CVE-2026-22856, CVE-2026-22857,
  CVE-2026-22858, CVE-2026-22859, CVE-2026-23530, CVE-2026-23531,
  CVE-2026-23532, CVE-2026-23533, CVE-2026-23534, CVE-2026-23732,
  CVE-2026-23883, CVE-2026-23884).

* Fri Dec 19 2025 Andrey Cherepanov <cas@altlinux.org> 3.20.0-alt1
- New version.

* Sun Dec 07 2025 Andrey Cherepanov <cas@altlinux.org> 3.19.0-alt1
- New version.

* Thu Dec 04 2025 Andrey Cherepanov <cas@altlinux.org> 3.17.2-alt2
- Use not-relocatible prefix (ALT #57066).

* Fri Nov 07 2025 Andrey Cherepanov <cas@altlinux.org> 3.17.2-alt1
- New version.

* Sun Sep 14 2025 Michael Shigorin <mike@altlinux.org> 3.17.0-alt2
- E2K: drop chrpath as unneeded

* Fri Aug 22 2025 Andrey Cherepanov <cas@altlinux.org> 3.17.0-alt1
- New version.

* Fri Jun 20 2025 Andrey Cherepanov <cas@altlinux.org> 3.16.0-alt1
- New version.

* Wed Jun 11 2025 Andrey Cherepanov <cas@altlinux.org> 3.15.0-alt2
- Fixes from Technogid:
  + Add gfx optimization parameters for freerdp-server.service
  + Add freerdp-locker service and timer
  + Modernize login and logout scripts
  + Fix behaviour for disconnect script

* Wed Apr 16 2025 Andrey Cherepanov <cas@altlinux.org> 3.15.0-alt1
- New version.

* Wed Apr 09 2025 Andrey Cherepanov <cas@altlinux.org> 3.14.1-alt2
- Completely exclude armh

* Thu Mar 27 2025 Andrey Cherepanov <cas@altlinux.org> 3.14.1-alt1
- New version.

* Sat Mar 15 2025 Andrey Cherepanov <cas@altlinux.org> 3.14.0-alt2
- Fix build for armh.

* Sat Mar 15 2025 Andrey Cherepanov <cas@altlinux.org> 3.14.0-alt1
- New version.

* Thu Mar 13 2025 Andrey Cherepanov <cas@altlinux.org> 3.13.0-alt2
- Build for armh.

* Sat Mar 08 2025 Andrey Cherepanov <cas@altlinux.org> 3.13.0-alt1
- New version.

* Fri Mar 07 2025 Andrey Cherepanov <cas@altlinux.org> 3.12.0-alt2
- Fix login scripts (thanks Technogid) and use they in service by default.
- Use build configuration from Technogid.

* Wed Feb 19 2025 Andrey Cherepanov <cas@altlinux.org> 3.12.0-alt1
- New version.

* Thu Jan 09 2025 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 3.9.0-alt1.1
- Obsolete e2k patch removed.

* Tue Oct 22 2024 Andrey Cherepanov <cas@altlinux.org> 3.9.0-alt1
- New version.

* Fri Oct 11 2024 Andrey Cherepanov <cas@altlinux.org> 3.8.0-alt2
- freerdp-shadow-cli: added /on-connect and /on-disconnect scripts support.
- freerdp-shadow-cli: add connection script examples.
- freerdp-server: added /etc/sysconfig/freerdp-server with preconfigured options.
- freerdp-shadow-cli: use preferred PAM module freerdp-server.
- Excluded support of armh architecture.

* Sun Sep 08 2024 Andrey Cherepanov <cas@altlinux.org> 3.8.0-alt1
- New version.

* Fri Aug 09 2024 Andrey Cherepanov <cas@altlinux.org> 3.7.0-alt1
- New version.

* Wed Jul 10 2024 Andrey Cherepanov <cas@altlinux.org> 3.6.3-alt1
- New version.

* Sat Jul 06 2024 Andrey Cherepanov <cas@altlinux.org> 3.6.2-alt1
- New version.

* Wed Apr 24 2024 Andrey Cherepanov <cas@altlinux.org> 3.5.1-alt1
- New version.

* Thu Apr 18 2024 Andrey Cherepanov <cas@altlinux.org> 3.5.0-alt1
- New version.
- Security fixes:
  + CVE-2024-32041 OutOfBound Read in zgfx_decompress_segment
  + CVE-2024-32039 Integer overflow & OutOfBound Write in clear_decompress_residual_data
  + CVE-2024-32040 integer underflow in nsc_rle_decode
  + CVE-2024-32458 OutOfBound Read in planar_skip_plane_rle
  + CVE-2024-32459 OutOfBound Read in ncrush_decompress
  + CVE-2024-32460 OutOfBound Read in interleaved_decompress

* Wed Mar 20 2024 Andrey Cherepanov <cas@altlinux.org> 3.4.0-alt1
- New version.
- Renamed to freerdp3.

* Thu Dec 14 2023 Andrey Cherepanov <cas@altlinux.org> 3.0.0-alt1
- New version (ALT #48801).
- Enabled GSSAPI support.
- Using Ninja for build.

* Wed Sep 20 2023 Andrey Cherepanov <cas@altlinux.org> 2.11.2-alt1
- New version.

* Tue Sep 19 2023 Andrey Cherepanov <cas@altlinux.org> 2.11.1-alt2
- Added freerdp-server.service - user service for remote access to desktop via RDP.

* Tue Sep 05 2023 Andrey Cherepanov <cas@altlinux.org> 2.11.1-alt1
- New version.

* Tue Aug 29 2023 Andrey Cherepanov <cas@altlinux.org> 2.11.0-alt1
- New version.

* Fri Jun 09 2023 Andrey Cherepanov <cas@altlinux.org> 2.10.0-alt3
- Used PAM for authenticate freerdp-shadow-cli (ALT #46465).

* Fri Jun 02 2023 Andrey Cherepanov <cas@altlinux.org> 2.10.0-alt2
- Moved freerdp-proxy to freerdp-server.

* Tue Mar 21 2023 Andrey Cherepanov <cas@altlinux.org> 2.10.0-alt1
- New version (ALT #45580).

* Fri Nov 18 2022 Andrey Cherepanov <cas@altlinux.org> 2.9.0-alt1
- New version.
- Fixed multiple client side input validation issues
  (CVE-2022-39316, CVE-2022-39317, CVE-2022-39318, CVE-2022-39319,
  CVE-2022-39320, CVE-2022-41877, CVE-2022-39347).

* Mon Nov 07 2022 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 2.8.1-alt1.1
- E2K: use chrpath instead of patchelf

* Fri Oct 14 2022 Andrey Cherepanov <cas@altlinux.org> 2.8.1-alt1
- New version.
- Security fixes for CVE-2022-39282, CVE-2022-39283.

* Fri Jul 29 2022 Andrey Cherepanov <cas@altlinux.org> 2.8.0-alt1
- New version.

* Mon Apr 25 2022 Andrey Cherepanov <cas@altlinux.org> 2.7.0-alt1
- New version.
- Security fixes for CVE-2022-24882, CVE-2022-24883.

* Sun Mar 13 2022 Andrey Cherepanov <cas@altlinux.org> 2.6.1-alt1
- New version.

* Tue Feb 22 2022 Andrey Cherepanov <cas@altlinux.org> 2.6.0-alt1
- New version.

* Wed Jan 12 2022 Andrey Cherepanov <cas@altlinux.org> 2.5.0-alt1
- New version.

* Thu Oct 21 2021 Andrey Cherepanov <cas@altlinux.org> 2.4.1-alt1
- New version.
- Security fixes:
  + CVE-2021-41159 Improper client input validation for gateway connections allows to overwrite memory
  + CVE-2021-41160 Improper region checks in all clients allow out of bound write to memory

* Thu Jul 29 2021 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 2.3.2-alt3
- Fixed build for Elbrus.

* Thu Jul 08 2021 Andrey Cherepanov <cas@altlinux.org> 2.3.2-alt2
- FTBFS: disable build with mbedtls-3.0.0 (https://github.com/FreeRDP/FreeRDP/issues/7163).

* Tue Mar 16 2021 Andrey Cherepanov <cas@altlinux.org> 2.3.2-alt1
- New version.

* Wed Mar 03 2021 Andrey Cherepanov <cas@altlinux.org> 2.3.1-alt1
- New version.

* Thu Feb 25 2021 Andrey Cherepanov <cas@altlinux.org> 2.3.0-alt1
- New version.

* Tue Jul 21 2020 Andrey Cherepanov <cas@altlinux.org> 2.2.0-alt1
- New version.
- Fixes:
  + CVE-2020-15103 - Integer overflow due to missing input sanitation in rdpegfx channel

* Wed Jul 01 2020 Andrey Cherepanov <cas@altlinux.org> 2.1.2-alt2
- Fix connect to Windows 7 (see https://github.com/FreeRDP/FreeRDP/issues/6299).

* Tue Jun 23 2020 Andrey Cherepanov <cas@altlinux.org> 2.1.2-alt1
- New version.
- Fixes:
  + CVE-2020-4033 Out of bound read in RLEDECOMPRESS
  + CVE-2020-4031 Use-After-Free in gdi_SelectObject
  + CVE-2020-4032 Integer casting vulnerability in `update_recv_secondary_order`
  + CVE-2020-4030 OOB read in `TrioParse`
  + CVE-2020-11099 OOB Read in license_read_new_or_upgrade_license_packet
  + CVE-2020-11098 Out-of-bound read in glyph_cache_put
  + CVE-2020-11097 OOB read in ntlm_av_pair_get
  + CVE-2020-11095 Global OOB read in update_recv_primary_order
  + CVE-2020-11096 Global OOB read in update_read_cache_bitmap_v3_order
  + Gateway RPC fixes for windows
  + Fixed resource fee race resulting in double free in USB redirection
  + Fixed wayland client crashes
  + Fixed X11 client mouse mapping issues (X11 mapping on/off)
  + Some proxy related improvements (capture module)
  + Code cleanup (use getlogin_r, ...)

* Wed May 20 2020 Andrey Cherepanov <cas@altlinux.org> 2.1.1-alt1
- New version.
- Fixes:
  + CVE: GHSL-2020-100 OOB Read in ntlm_read_ChallengeMessage
  + CVE: GHSL-2020-101 OOB Read in security_fips_decrypt due to uninitialized value
  + CVE: GHSL-2020-102 OOB Write in crypto_rsa_common

* Sun May 10 2020 Andrey Cherepanov <cas@altlinux.org> 2.1.0-alt1
- New version (2.1.0) (Fixes: CVE-2020-11039, CVE-2020-11038, CVE-2020-11043, CVE-2020-11040, CVE-2020-11041, CVE-2020-11019, CVE-2020-11017, CVE-2020-11018).

* Fri Apr 10 2020 Andrey Cherepanov <cas@altlinux.org> 2.0.0-alt5
- New version (2.0.0) (Fixes: CVE-2020-11521, CVE-2020-11522, CVE-2020-11523, CVE-2020-11524, CVE-2020-11525, CVE-2020-11526).

* Wed Nov 20 2019 Andrey Cherepanov <cas@altlinux.org> 2.0.0-alt4.git20190806
- Enable support of icu and vaapi.
- Build liburbdrc-client.so (ALT #34230).
- Change maintainer.
- Set package license according to SPDX.

* Mon Aug 12 2019 Andrey Cherepanov <cas@altlinux.org> 2.0.0-alt3.git20190806
- New snapshot from upstream git repository.
- Build from upstream git.
- Enable support of ffmpeg, wayland, mbedtls, gsm, lame, faad, faac, soxr.

* Sat Jun 22 2019 Igor Vlasenko <viy@altlinux.ru> 2.0.0-alt2.git20181120
- NMU: remove rpm-build-ubt from BR:

* Wed Nov 21 2018 Pavel Nakonechnyi <zorg@altlinux.org> 2.0.0-alt1.git20181120
- Fifth release candidate for 2.0.0:
- multiple CVE fixes
- various bugfixes and improvements

* Thu Aug 30 2018 Grigory Ustinov <grenka@altlinux.org> 2.0.0-alt1.git20180801.S1.1
- NMU: Rebuild with new openssl 1.1.0.

* Thu Aug 02 2018 Pavel Nakonechnyi <zorg@altlinux.org> 2.0.0-alt1.git20180801.S1
- Fourth release candidate for 2.0.0

* Tue Apr 17 2018 Pavel Nakonechnyi <zorg@altlinux.org> 2.0.0-alt1.git20180411.S1
- Third release candidate for 2.0.0
- Fix gstreamer-1.0 detection is not needed now

* Tue Sep 26 2017 Alexey Shabalin <shaba@altlinux.ru> 2.0.0-alt1.git20170724.S1
- Fix gstreamer-1.0 detection
- increase release number for allow backport to p8

* Wed Jul 26 2017 Alexey Shabalin <shaba@altlinux.ru> 2.0.0-alt0.git20170724
- First release candidate for 2.0.0

* Wed Jan 11 2017 Alexey Shabalin <shaba@altlinux.ru> 2.0.0-alt0.git20170109.2
- move libfreerdp-shadow.so.* to libfreerdp-server package

* Tue Jan 10 2017 Alexey Shabalin <shaba@altlinux.ru> 2.0.0-alt0.git20170109
- upstream git snapshot 8fd926f08524bcdad8adbb5d908ebb1ad2ce6106

* Tue Apr 12 2016 Alexey Shabalin <shaba@altlinux.ru> 2.0.0-alt0.git20160411
- upstream git snapshot 11d113872fe254a2472e99a40f8be7237d5a82d3

* Wed Apr 06 2016 Alexey Shabalin <shaba@altlinux.ru> 2.0.0-alt0.git20160331
- upstream git snapshot a0d9969a3030a8056eacbe8b2e7362274d0a9c4b
- drop directfb dfreerdp package
- build with wayland support
- build with gstreamer-1.0 support
- split libwinpr,librdtk,libuwac library and devel files
- build server package

* Mon Jun 15 2015 Mikhail Kolchin <mvk@altlinux.org> 1.1.0-alt2.beta1
- disable gstreamer support (ALT #31013)

* Sun Mar 22 2015 Mikhail Kolchin <mvk@altlinux.org> 1.1.0-alt1.beta1
- stable-1.1 snapshot 770c67d340d5f0a7b48d53a1ae0fc23aff748fc4

* Wed Oct 02 2013 Sergey V Turchin <zerg@altlinux.org> 1.0.2-alt4
- fix typo for compile on arm

* Wed Oct 02 2013 Sergey V Turchin <zerg@altlinux.org> 1.0.2-alt3
- don't build ffmpeg module (ALT#29416)

* Mon Sep 30 2013 Sergey V Turchin <zerg@altlinux.org> 1.0.2-alt2
- separate patches
- fix compile flags

* Wed Sep 18 2013 Andrey Cherepanov <cas@altlinux.org> 1.0.2-alt1
- New verson (ALT #28716)
- Pack freerdp keymaps

* Thu Mar 22 2012 Slava Dubrovskiy <dubrsl@altlinux.org> 1.0.1-alt2
- Build git fd465f551c34b1ae415f76be4aefeb0fef770de7

* Tue Feb 07 2012 Slava Dubrovskiy <dubrsl@altlinux.org> 1.0.1-alt1
- New release

* Tue Jan 17 2012 Slava Dubrovskiy <dubrsl@altlinux.org> 1.0.0-alt2
- New release

* Sun Jan 08 2012 Slava Dubrovskiy <dubrsl@altlinux.org> 1.0-alt1.beta5
- New version

* Sat Dec 10 2011 Slava Dubrovskiy <dubrsl@altlinux.org> 1.0-alt1.beta3
- New version

* Sat Nov 12 2011 Slava Dubrovskiy <dubrsl@altlinux.org> 1.0-alt1.beta1
- New version (ALT #24784)
- Update spec for use cmake
- Change license
- Rename subpackage dfbfreerdp -> dfreerdp

* Mon Nov 15 2010 Slava Dubrovskiy <dubrsl@altlinux.org> 0.8.2-alt1
- new version

* Thu Oct 28 2010 Mykola Grechukh <gns@altlinux.ru> 0.8.1-alt2
- added patch

* Thu Oct 28 2010 Mykola Grechukh <gns@altlinux.ru> 0.8.1-alt1
- new version

* Fri Aug 06 2010 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7.3-alt2
- Rename subpackage freerdp-devel -> libfreerdp-devel

* Thu Aug 05 2010 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7.3-alt1
- New version

* Fri Jul 16 2010 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7.2-alt2
- Fix undefined symbols

* Fri Jul 16 2010 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7.2-alt1
- Build for ALT

* Tue Mar 16 2010 Mads Kiilerich <mads@kiilerich.com> - 0.0.1-1
- Initial "upstream" freerdp spec - made and tested for Fedora 12
