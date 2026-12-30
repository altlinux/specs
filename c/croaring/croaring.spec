%define abiversion 34

Name: croaring
Version: 5.8.1
Release: alt1

Summary: Roaring bitmaps in C (and C++)

License: Apache-2.0
Group: System/Libraries
Url: https://github.com/RoaringBitmap/CRoaring

# Source-url: https://github.com/RoaringBitmap/CRoaring/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake
BuildRequires: gcc-c++

%description
Roaring bitmaps are compressed bitmaps which tend to outperform conventional
compressed bitmaps such as WAH, EWAH or Concise. They are used by several
major systems such as Apache Lucene, Apache Druid, Apache Spark, and LinkedIn.

%package -n libroaring%abiversion
Summary: CRoaring shared library
Group: System/Libraries
Obsoletes: libroaring33 < %EVR

%description -n libroaring%abiversion
Shared library for CRoaring bitmaps.

%package -n libroaring-devel
Summary: Development files for CRoaring
Group: Development/C
Requires: libroaring%abiversion = %EVR

%description -n libroaring-devel
Header files and CMake configuration for developing with CRoaring.

%prep
%setup

%build
%cmake \
    -DBUILD_SHARED_LIBS=ON \
    -DENABLE_ROARING_TESTS=OFF \
    -DROARING_USE_CPM=OFF
%cmake_build

%install
%cmake_install

%files -n libroaring%abiversion
%doc LICENSE
%_libdir/libroaring.so.%abiversion
%_libdir/libroaring.so.%version

%files -n libroaring-devel
%doc README.md
%_includedir/roaring/
%_libdir/libroaring.so
%_libdir/cmake/roaring/
%_libdir/pkgconfig/roaring.pc

%changelog
* Mon Dec 28 2026 Vitaly Lipatov <lav@altlinux.ru> 5.8.1-alt1
- new version 5.8.1
- switch to libroaring34 (SONAME bump)
- obsolete libroaring33 on upgrade

* Tue Dec 22 2026 Vitaly Lipatov <lav@altlinux.ru> 5.7.1-alt1
- new version 5.7.1
- switch to libroaring33 (SONAME bump)
- obsolete libroaring32 on upgrade

* Mon Dec 07 2026 Vitaly Lipatov <lav@altlinux.ru> 5.6.1-alt1
- new version 5.6.1
- switch to libroaring32 (SONAME bump).

* Thu Nov 12 2026 Vitaly Lipatov <lav@altlinux.ru> 5.5.5-alt1
- new version 5.5.5

* Thu Nov 05 2026 Vitaly Lipatov <lav@altlinux.ru> 5.5.1-alt1
- new version 5.5.1
- switch to libroaring31 (soname bump).
- use rpm-build-cmake.

* Sun Oct 11 2026 Vitaly Lipatov <lav@altlinux.ru> 5.2.3-alt1
- new version 5.2.3
- rename libroaring22 to libroaring28 (soname bump)

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 4.7.2-alt1
- new version 4.7.2
- rename libroaring21 to libroaring22 (soname bump)

* Tue May 05 2026 Vitaly Lipatov <lav@altlinux.ru> 4.6.1-alt1
- new version 4.6.1
- rename libroaring18 to libroaring21 (soname bump)

* Mon Mar 30 2026 Vitaly Lipatov <lav@altlinux.ru> 4.3.2-alt1
- initial build for ALT Sisyphus
