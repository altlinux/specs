%define _unpackaged_files_terminate_build 1
%def_enable libwebpmux
%def_enable libwebpdemux
%def_enable libwebpdecoder
%def_enable sdl
%def_enable java
# disabled by default
%def_disable libwebpextras
# https://chromium.googlesource.com/webm/libwebp-test-data required
# see tests/README
%def_disable check
%define sover 7
%define java_home %_jvmdir/jre

Name: libwebp
Version: 1.6.0
Release: alt1.3

Summary: Library and tools for the WebP graphics format
License: BSD-3-Clause
Group: System/Libraries
Url: http://webmproject.org/

Vcs: https://chromium.googlesource.com/webm/libwebp

Source: https://storage.googleapis.com/downloads.webmproject.org/releases/webp/%name-%version.tar.gz
Patch1: libwebp-1.6.0-alt-cmake.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake gcc-c++
BuildRequires: libgomp-devel libjpeg-devel libpng-devel libtiff-devel
BuildRequires: libgif-devel libfreeglut-devel zlib-devel
%{?_enable_sdl:BuildRequires: libSDL2-devel}

%if_enabled java
BuildRequires(pre): rpm-macros-java
BuildRequires: java-devel
BuildRequires: swig
%endif

%description
WebP is an image format that does lossy compression of digital
photographic images. WebP consists of a codec based on VP8, and a
container based on RIFF. Webmasters, web developers and browser
developers can use WebP to compress, archive and distribute digital
images more efficiently.

%package -n %name%sover
Summary: Libraries for the WebP graphics format
Group: System/Libraries
Provides: %name = %EVR
Obsoletes: libwebp = 0.4.0-alt1

%description -n %name%sover
WebP is an image format that does lossy compression of digital
photographic images. WebP consists of a codec based on VP8, and a
container based on RIFF. Webmasters, web developers and browser
developers can use WebP to compress, archive and distribute digital
images more efficiently.

%package devel
Summary: Development files for libwebp, a library for the WebP format
Group: Development/C
Requires: %name%sover = %EVR

%description devel
WebP is an image format that does lossy compression of digital
photographic images. WebP consists of a codec based on VP8, and a
container based on RIFF. Webmasters, web developers and browser
developers can use WebP to compress, archive and distribute digital
images more efficiently.

%package tools
Summary: The WebP command line tools
Group: System/Libraries
Requires: %name%sover = %EVR

%description tools
WebP is an image format that does lossy compression of digital
photographic images. WebP consists of a codec based on VP8, and a
container based on RIFF. Webmasters, web developers and browser
developers can use WebP to compress, archive and distribute digital
images more efficiently.

%if_enabled java
%package java
Summary: Java and JNI bindings for libwebp
Group: Development/Java

%description java
The com.google.webp Java API and its JNI module encode and decode
WebP images using the system libwebp library.
%endif

%prep
%setup
%patch1 -b .cmake

%build
%add_optflags %(getconf LFS_CFLAGS)
%ifarch %e2k
# this trick forces WEBP to actually use the SIMD code
# without it the SIMD code is compiled but never used
export CFLAGS="%optflags -DEMSCRIPTEN"
%endif
%cmake \
    -DBUILD_SHARED_LIBS=ON \
    -DWEBP_LINK_STATIC=OFF \
    %{?_disable_sdl:-DWEBP_BUILD_ANIM_UTILS=OFF}
%nil
%cmake_build

%if_enabled java
mkdir -p swig/generated/com/google/webp swig/classes
swig -java -package com.google.webp -outdir swig/generated/com/google/webp \
    -o swig/generated/libwebp_java_wrap.c swig/libwebp.swig
%javac --release 8 -d swig/classes swig/generated/com/google/webp/*.java
%jar cf swig/generated/libwebp.jar -C swig/classes .
%__cc %optflags -fPIC -shared -fno-strict-aliasing -Wl,--no-undefined \
    -I%java_home/include -I%java_home/include/linux -Isrc \
    swig/generated/libwebp_java_wrap.c \
    -L%_cmake__builddir -lwebp -o swig/generated/libwebp_jni.so
%endif

%install
%cmake_install
%if_enabled java
install -Dm644 swig/generated/libwebp.jar %buildroot%_jnidir/libwebp.jar
install -Dm755 swig/generated/libwebp_jni.so \
    %buildroot%_libdir/%name/libwebp_jni.so
%endif

%check
%cmake_build -t test

%files -n %name%sover
%_libdir/%name.so.%{sover}*
%_libdir/libsharpyuv.so.*
%{?_enable_libwebpmux:%_libdir/%{name}mux.so.*}
%{?_enable_libwebpdemux:%_libdir/%{name}demux.so.*}
%{?_enable_libwebpdecoder:%_libdir/%{name}decoder.so.*}

%if_enabled java
%files java
%_jnidir/libwebp.jar
%dir %_libdir/%name
%_libdir/%name/libwebp_jni.so
%endif

%files devel
%dir %_includedir/webp
%_includedir/webp/decode.h
%_includedir/webp/encode.h
%_includedir/webp/types.h
%_includedir/webp/sharpyuv/
%if_enabled libwebpmux
%_includedir/webp/mux.h
%_includedir/webp/mux_types.h
%endif
%{?_enable_libwebpdemux:%_includedir/webp/demux.h}
%_libdir/%name.so
%_libdir/libsharpyuv.so
%{?_enable_libwebpmux:%_libdir/%{name}mux.so}
%{?_enable_libwebpdemux:%_libdir/%{name}demux.so}
%{?_enable_libwebpdecoder:%_libdir/%{name}decoder.so}
%_pkgconfigdir/%name.pc
%_pkgconfigdir/libsharpyuv.pc
%{?_enable_libwebpmux:%_pkgconfigdir/%{name}mux.pc}
%{?_enable_libwebpdemux:%_pkgconfigdir/%{name}demux.pc}
%{?_enable_libwebpdecoder:%_pkgconfigdir/%{name}decoder.pc}
%_libdir/cmake/WebP/WebPConfig.cmake
%_libdir/cmake/WebP/WebPConfigVersion.cmake
%_libdir/cmake/WebP/WebPTargets-release.cmake
%_libdir/cmake/WebP/WebPTargets.cmake

%files tools
%_bindir/cwebp
%_bindir/dwebp
%_man1dir/cwebp.1.*
%_man1dir/dwebp.1.*

%if_enabled libwebpmux
%_bindir/gif2webp
%_bindir/img2webp
%_bindir/webpinfo
%_bindir/webpmux
%_man1dir/gif2webp.1.*
%_man1dir/webpinfo.1.*
%_man1dir/webpmux.1.*
%_man1dir/img2webp.1.*
%endif
%{?_enable_libwebpdemux:%_bindir/vwebp}
%{?_enable_libwebpdemux:%_man1dir/vwebp.1.*}

%changelog
* Fri Dec 04 2026 Yuri N. Sedunov <aris@altlinux.org> 1.6.0-alt1.3
- new -java* subpackages by xeno@ (ALT #61764)

* Mon May 18 2026 Yuri N. Sedunov <aris@altlinux.org> 1.6.0-alt1.2
- restored libpng support after switch to CMake (ALT #59235)

* Mon Aug 04 2025 Yuri N. Sedunov <aris@altlinux.org> 1.6.0-alt1.1
- switched build to CMake (ALT #55478)

* Thu Jul 10 2025 Yuri N. Sedunov <aris@altlinux.org> 1.6.0-alt1
- 1.6.0

* Fri Dec 20 2024 Yuri N. Sedunov <aris@altlinux.org> 1.5.0-alt1
- 1.5.0

* Sat Apr 13 2024 Yuri N. Sedunov <aris@altlinux.org> 1.4.0-alt1
- 1.4.0

* Thu Sep 14 2023 Yuri N. Sedunov <aris@altlinux.org> 1.3.2-alt1
- 1.3.2 (fixed CVE-2023-4863)

* Thu Jun 29 2023 Yuri N. Sedunov <aris@altlinux.org> 1.3.1-alt1
- 1.3.1 (fixed CVE-2023-1999)

* Sun Jan 15 2023 Yuri N. Sedunov <aris@altlinux.org> 1.3.0-alt1
- 1.3.0

* Sat Aug 06 2022 Yuri N. Sedunov <aris@altlinux.org> 1.2.4-alt1
- 1.2.4

* Sat Jul 16 2022 Yuri N. Sedunov <aris@altlinux.org> 1.2.3-alt1
- 1.2.3

* Thu Jan 20 2022 Yuri N. Sedunov <aris@altlinux.org> 1.2.2-alt1
- 1.2.2

* Sat Aug 14 2021 Yuri N. Sedunov <aris@altlinux.org> 1.2.1-alt1
- 1.2.1 (security update, see NEWS)

* Wed Jun 02 2021 Yuri N. Sedunov <aris@altlinux.org> 1.2.0-alt2
- ilyakurdyukov@: enabled use of SIMD code on Elbrus

* Sat Jan 30 2021 Yuri N. Sedunov <aris@altlinux.org> 1.2.0-alt1
- 1.2.0

* Tue Jan 07 2020 Yuri N. Sedunov <aris@altlinux.org> 1.1.0-alt1
- 1.1.0

* Sun Jul 14 2019 Yuri N. Sedunov <aris@altlinux.org> 1.0.3-alt1
- 1.0.3

* Sat Jan 19 2019 Yuri N. Sedunov <aris@altlinux.org> 1.0.2-alt1
- 1.0.2

* Thu Nov 22 2018 Yuri N. Sedunov <aris@altlinux.org> 1.0.1-alt1
- 1.0.1

* Thu Oct 18 2018 Yuri N. Sedunov <aris@altlinux.org> 1.0.0-alt2.1
- rebuilt with improved libfreeglut-devel

* Wed Oct 17 2018 Yuri N. Sedunov <aris@altlinux.org> 1.0.0-alt2
- rebuild against libglut.so.3 from libGLUT package

* Sat Apr 21 2018 Yuri N. Sedunov <aris@altlinux.org> 1.0.0-alt1
- 1.0.0

* Thu Nov 30 2017 Yuri N. Sedunov <aris@altlinux.org> 0.6.1-alt1
- 0.6.1

* Wed Feb 08 2017 Yuri N. Sedunov <aris@altlinux.org> 0.6.0-alt1
- 0.6.0

* Wed Dec 28 2016 Yuri N. Sedunov <aris@altlinux.org> 0.5.2-alt1
- 0.5.2 (fixed CVE-2016-8888, CVE-2016-9085)

* Thu Aug 18 2016 Yuri N. Sedunov <aris@altlinux.org> 0.5.1-alt1
- 0.5.1

* Thu Jan 21 2016 Yuri N. Sedunov <aris@altlinux.org> 0.5.0-alt1
- 0.5.0

* Thu Nov 26 2015 Yuri N. Sedunov <aris@altlinux.org> 0.4.4-alt1
- 0.4.4

* Mon Mar 16 2015 Yuri N. Sedunov <aris@altlinux.org> 0.4.3-alt1
- 0.4.3

* Thu Nov 13 2014 Yuri N. Sedunov <aris@altlinux.org> 0.4.2-alt1
- 0.4.2

* Sat Aug 23 2014 Yuri N. Sedunov <aris@altlinux.org> 0.4.1-alt1
- 0.4.1

* Thu Feb 13 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.4.0-alt2.2
- libwebp5: add O: libwebp = 0.4.0-alt1.

* Wed Feb 12 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.4.0-alt2.1
- libwebp5: remove obsolete.

* Wed Feb 12 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.4.0-alt2
- libwebp: add so version to package name.

* Sat Jan 04 2014 Yuri N. Sedunov <aris@altlinux.org> 0.4.0-alt1
- 0.4.0

* Mon Oct 21 2013 Yuri N. Sedunov <aris@altlinux.org> 0.3.1-alt1
- 0.3.1

* Thu Apr 11 2013 Yuri N. Sedunov <aris@altlinux.org> 0.3.0-alt1
- 0.3.0

* Tue Mar 05 2013 Yuri N. Sedunov <aris@altlinux.org> 0.2.1-alt1
- 0.2.1

* Fri Oct 05 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.1.3-alt1.1
- Rebuilt with libpng15

* Mon Jan 09 2012 Victor Forsiuk <force@altlinux.org> 0.1.3-alt1
- 0.1.3

* Wed Jul 13 2011 Victor Forsiuk <force@altlinux.org> 0.1.2-alt1
- Initial build.
