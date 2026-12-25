%define soversion 1.3
Name: libcodec2
Version: 1.3.0
Release: alt1

Summary: libcodec2 is a library for the codec2 low bit rate speech codec
License: LGPLv2.1
Group: System/Libraries

Url: https://github.com/drowe67/codec2
Source0: %name-%version.tar
Source1: %name.watch

BuildRequires: cmake gcc-c++

%description
libcodec2 is a library for the codec2 low bit rate speech codec.

%package devel
Summary: codec2 development files
Group: Development/C
Requires: libcodec2_%soversion = %EVR

%description devel
codec2 development files.

%package -n libcodec2_%soversion
Summary: libcodec2 is a library for the codec2 low bit rate speech codec
Group: System/Libraries

%description -n libcodec2_%soversion
libcodec2 is a library for the codec2 low bit rate speech codec.

%prep
%setup
%ifarch %e2k
# unsupported as of lcc 1.25.17 (mcst#5133)
sed -i 's,-finstrument-functions,,' unittest/CMakeLists.txt
sed -i '/#define USE_VECTOR_OPS 1/d' src/cohpsk.c
sed -i 's/^inline void/static &/' src/cohpsk.c
%endif

%build
%cmake
%cmake_build

%install
%cmake_install

# Create and install pkgconfig file
mkdir -p %buildroot%_libdir/pkgconfig
cat > %buildroot%_libdir/pkgconfig/codec2.pc << EOF
prefix=%prefix
exec_prefix=\${prefix}
includedir=\${prefix}/include/codec2
libdir=\${exec_prefix}/%_lib
Name: codec2
Description: Next-Generation Digital Voice for Two-Way Radio
Version: %version
Cflags: -I\${includedir}
Libs: -L\${libdir} -lcodec2
EOF


%files -n libcodec2_%soversion
%_libdir/libcodec2.so.%soversion

%files devel
%_includedir/codec2
%_libdir/cmake/codec2
%_libdir/libcodec2.so
%_libdir/pkgconfig/codec2.pc

%changelog
* Thu Dec 24 2026 Anton Farygin <rider@altlinux.org> 1.3.0-alt1
- 1.2.0 -> 1.3.0

* Tue Feb 13 2024 Anton Farygin <rider@altlinux.ru> 1.2.0-alt1
- 1.0.5 -> 1.2.0

* Thu Oct 06 2022 Anton Farygin <rider@altlinux.ru> 1.0.5-alt1
- 1.0.3 -> 1.0.5

* Sat Jan 29 2022 Anton Farygin <rider@altlinux.ru> 1.0.3-alt1
- 1.0.1 -> 1.0.3

* Tue Jan 18 2022 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 1.0.1-alt1.1
- fixed build for Elbrus

* Wed Sep 29 2021 Anton Farygin <rider@altlinux.ru> 1.0.1-alt1
- 1.0.1

* Fri Aug 13 2021 Michael Shigorin <mike@altlinux.org> 0.9.2-alt1.2
- E2K: avoid lcc-unsupported option

* Tue Apr 27 2021 Arseny Maslennikov <arseny@altlinux.org> 0.9.2-alt1.1
- NMU: spec: adapted to new cmake macros.

* Mon Jun 29 2020 Anton Farygin <rider@altlinux.ru> 0.9.2-alt1
- 0.9.2

* Thu Aug 09 2018 Anton Farygin <rider@altlinux.ru> 0.8.1-alt1
- 0.8.1

* Tue Oct 03 2017 Anton Farygin <rider@altlinux.ru> 0.7-alt1
- 0.7

* Fri Oct 21 2016 Anton Farygin <rider@altlinux.ru> 0.5.1-alt1
- new version

* Thu Feb 18 2016 Anton Farygin <rider@altlinux.ru> 0.5-alt1
- first build for Sisyphus
