%define _unpackaged_files_terminate_build 1
%define abiversion 20

Name:    pdal
Version: 2.10.2
Release: alt1

Summary: PDAL is Point Data Abstraction Library. GDAL for point cloud data.
License: BSD-3-Clause
Group:   Other
Url:     https://github.com/PDAL/PDAL

Source: PDAL-%version.tar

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
%summary

%package -n lib%name%abiversion
Summary: Library of %name
Group: System/Libraries

%description -n lib%name%abiversion
%summary

%package -n lib%{name}-devel
Summary: Development files for %name
Group: Development/C++
Requires: lib%name%abiversion = %EVR

%description -n lib%{name}-devel
%summary

%prep
%setup -n PDAL-%version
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
       -DWITH_TESTS=false \
       -DWITH_ZSTD=OFF
%ninja_build -C "%_cmake__builddir"

%install
%ninja_install -C "%_cmake__builddir"

%files
%doc README.md LICENSE.txt
%_bindir/%name
%_libdir/libpdal_plugin_kernel_fauxplugin.so.%{abiversion}
%_libdir/libpdal_plugin_kernel_fauxplugin.so.%{abiversion}.*

%files -n lib%name%abiversion
%_libdir/libpdalcpp.so.%{abiversion}
%_libdir/libpdalcpp.so.%{abiversion}.*

%files -n lib%name-devel
%_bindir/pdal-config
%_includedir/*
%_libdir/*.so
%_libdir/cmake/PDAL
%_libdir/pkgconfig/%name.pc

%changelog
* Wed Dec 02 2026 Vitaly Lipatov <lav@altlinux.ru> 2.10.2-alt1
- New version 2.10.2.
- Build without the unused ZSTD support.
- Split ABI .20 into libpdal20 and keep libpdal for the legacy ABI.
- Keep the faux plugin in pdal.

* Mon Oct 12 2026 Vitaly Lipatov <lav@altlinux.ru> 2.9.3-alt2.1
- NMU: drop unused libcryptopp-devel from BuildRequires (crypto++ is not used upstream).

* Mon Jun 15 2026 Andrey Cherepanov <cas@altlinux.org> 2.9.3-alt2
- Rebuilt with GDAL 3.13.1.

* Thu Nov 27 2025 Andrey Cherepanov <cas@altlinux.org> 2.9.3-alt1
- New version.

* Tue Sep 09 2025 Andrey Cherepanov <cas@altlinux.org> 2.9.2-alt1
- New version.

* Tue Mar 25 2025 Andrey Cherepanov <cas@altlinux.org> 2.8.4-alt1
- New version.

* Mon Mar 10 2025 Andrey Cherepanov <cas@altlinux.org> 2.8.1-alt2
- FTBFS: remove support for missing HDF.

* Sat Oct 26 2024 Andrey Cherepanov <cas@altlinux.org> 2.8.1-alt1
- New version.

* Fri Sep 06 2024 Andrey Cherepanov <cas@altlinux.org> 2.8.0-alt1
- New version.

* Sat Jun 29 2024 Andrey Cherepanov <cas@altlinux.org> 2.7.2-alt1
- New version.

* Thu Mar 28 2024 Andrey Cherepanov <cas@altlinux.org> 2.7.1-alt1
- New version.

* Wed Mar 13 2024 Andrey Cherepanov <cas@altlinux.org> 2.7.0-alt1
- New version.

* Thu Feb 29 2024 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 2.6.3-alt2
- Fixed build for Elbrus.

* Wed Feb 07 2024 Andrey Cherepanov <cas@altlinux.org> 2.6.3-alt1
- New version.

* Tue Dec 12 2023 Andrey Cherepanov <cas@altlinux.org> 2.6.2-alt1
- New version.

* Sat Nov 25 2023 Andrey Cherepanov <cas@altlinux.org> 2.6.1-alt1
- New version.

* Fri Oct 13 2023 Andrey Cherepanov <cas@altlinux.org> 2.6.0-alt1
- New version.

* Sun Aug 20 2023 Andrey Cherepanov <cas@altlinux.org> 2.5.6-alt2
- Added libcurl-devel.

* Sat Aug 19 2023 Andrey Cherepanov <cas@altlinux.org> 2.5.6-alt1
- New version.

* Sun Jun 25 2023 Andrey Cherepanov <cas@altlinux.org> 2.5.5-alt1
- Initial build for Sisyphus.
