%define _unpackaged_files_terminate_build 1
%define oname pdal
%define abiversion 19

Name:    lib%{oname}%{abiversion}
Version: 2.9.3
Release: alt3

Summary: PDAL legacy library for libpdalcpp.so.%{abiversion}
License: BSD-3-Clause
Group:   System/Legacy libraries
Url:     https://github.com/PDAL/PDAL

Source: PDAL-%version.tar
Patch0: 0001-build-fix-with-GDAL-master-4929.patch

BuildRequires(pre): cmake
BuildRequires(pre): rpm-build-ninja
BuildRequires: gcc-c++
BuildRequires: bash-completion
BuildRequires: libcurl-devel
BuildRequires: libgdal-devel
BuildRequires: libgeotiff-devel
BuildRequires: liblz4-devel
BuildRequires: libpnetcdf-devel
BuildRequires: libssl-devel
%ifnarch %e2k
BuildRequires: libunwind-devel
%endif
BuildRequires: libxml2-devel
BuildRequires: libzstd-devel
BuildRequires: python3-devel
BuildRequires: libsqlite3-devel
BuildRequires: zlib-devel
BuildRequires: libidn2-devel
# TODO: https://bugzilla.altlinux.org/57354
BuildRequires: gdal
BuildRequires: libgdal-devel

%description
Legacy PDAL library with libpdalcpp.so.%{abiversion} for applications using the old ABI.

%package -n lib%{oname}
Summary: PDAL runtime library (legacy)
Group: System/Legacy libraries

%description -n lib%{oname}
Legacy runtime library for PDAL applications using libpdalcpp.so.%{abiversion}.

%prep
%setup -n PDAL-%version
%patch0 -p1
%ifnarch %e2k
sed -i '/{CMAKE_DL_LIBS}/a unwind' CMakeLists.txt
%endif
%ifarch %e2k
# need to disable workarounds for GCC
sed -i "s/EIGEN_GNUC_AT_LEAST(6,0)/0/" \
	vendor/eigen/Eigen/src/Core/products/GeneralBlockPanelKernel.h
%endif

%build
%cmake -GNinja -Wno-dev \
       -DPDAL_LIB_INSTALL_DIR=%_libdir \
       -DWITH_TESTS=false
%ninja_build -C "%_cmake__builddir"

%install
%ninja_install -C "%_cmake__builddir"
rm -rv %buildroot%_bindir %buildroot%_includedir
rm -rv %buildroot%_libdir/cmake %buildroot%_libdir/pkgconfig
find %buildroot%_libdir -mindepth 1 -maxdepth 1 ! -name 'libpdalcpp.so.%{abiversion}*' -exec rm -rv {} +

%files -n lib%{oname}
%_libdir/libpdalcpp.so.%{abiversion}*

%changelog
* Fri Dec 18 2026 Vitaly Lipatov <lav@altlinux.ru> 2.9.3-alt3
- build legacy libpdalcpp.so.19 only (Shared Libs Policy).
- drop unused libcryptopp-devel from BuildRequires.
