%define _libexecdir %_prefix/libexec

%def_disable clang
%def_without docs

Name: dtkcore
Version: 6.7.57
Release: alt1

Summary: Deepin tool kit core modules

License: LGPL-3.0+
Group: Graphical desktop/Other
Url: https://github.com/linuxdeepin/dtkcore
VCS: https://github.com/linuxdeepin/dtkcore

# Source-url: %url/archive/%version/%name-%version.tar.gz
Source: %name-%version.tar
Patch0: %name-%version-%release.patch

Provides: libdtk5-core = %EVR
Obsoletes: libdtk5-core < %EVR
Provides: dtk5-core = %EVR
Obsoletes: dtk5-core < %EVR

# Common BuildRequires.
BuildRequires(pre): rpm-build-ninja deepin-desktop-base
BuildRequires: cmake rpm-build-python3 dtk6-common-devel libsystemd-devel libuchardet-devel libspdlog-devel libicu-devel libdbus-devel

%if_enabled clang
BuildRequires: clang-devel lld-devel
%else
BuildRequires: gcc-c++
%endif

# DTK6 BuildRequires.
BuildRequires(pre): rpm-macros-dqt6
BuildRequires: dqt6-base-devel libdtk6log-devel libdqt6-dbus libdqt6-xml
%if_with docs
BuildRequires: dqt6-base-doc
%endif

# DTK5 BuildRequires.
BuildRequires(pre): rpm-macros-dqt5
BuildRequires: libdtklog-devel libgsettings-dqt5-devel dqt5-base-devel libgio-devel libdqt5-xml
%if_with docs
BuildRequires: dqt5-base-doc
%endif

Requires: libdqt5-dbus = %_dqt5_version

%description
Deepin tool kit core modules.

%package -n lib%{name}5
Summary: Libraries for %name
Group: System/Libraries
Requires: libdqt5-core = %_dqt5_version

%description -n lib%{name}5
Deepin tool kit core modules.
Libraries for %name.

%package -n lib%name-devel
Summary: Development package for %name
Group: Development/KDE and QT
Provides: dtk5-core-devel = %EVR
Obsoletes: dtk5-core-devel < %EVR
Requires: dtkcore = %EVR

%description -n lib%name-devel
Header files and libraries for %name.

%package -n dtk6core
Summary: Deepin tool kit core modules
Group: Graphical desktop/Other

%description -n dtk6core
Deepin tool kit core modules.

%package -n libdtk6core6
Summary: Libraries for dtk6core
Group: System/Libraries
Requires: libdqt6-core = %_dqt6_version

%description -n libdtk6core6
Deepin tool kit core modules.
Libraries for dtk6core.

%package -n libdtk6core-devel
Summary: Development package for dtk6core
Group: Development/KDE and QT
Provides: dtk6-core-devel = %EVR
Obsoletes: dtk6-core-devel < %EVR
Requires: dtk6core = %EVR

%description -n libdtk6core-devel
Header files and libraries for dtk6core.

%if_with docs
%package doc
Summary: %name documantation
Group: Documentation
BuildArch: noarch
Provides: dtk5-core-doc = %EVR
Obsoletes: dtk5-core-doc < %EVR

%description doc
This package provides %name documantation.

%package -n dtk6core-doc
Summary: dtk6core documantation
Group: Documentation
BuildArch: noarch
Provides: dtk6-core-doc = %EVR
Obsoletes: dtk6-core-doc < %EVR

%description -n dtk6core-doc
This package provides  dtk6coredocumantation.
%endif

%prep
%setup
%patch0 -p1

sed \
  -e 's|/etc/os-version|/etc/uos-version|g' \
  -i src/dsysinfo.cpp \
  -i tests/dsysinfo_stub.cpp \
  -i tests/ut_dsysinfo.cpp

%build
%if_enabled clang
export CC=clang CXX=clang++ LDFLAGS="-fuse-ld=lld $LDFLAGS"
%endif

echo "Start DTK6 build."
%DQ6build \
  -DDTK5=OFF \
  -DCMAKE_INSTALL_LIBDIR=%_lib \
  -DDTK_VERSION=%version \
  -DLIBRARY_INSTALL_DIR=%_lib \
  -DBUILD_WITH_SYSTEMD=ON \
%if_without docs
  -DBUILD_DOCS=OFF \
%endif
  -DMKSPECS_INSTALL_DIR=%_dqt6_mkspecsdir/modules \
#

echo "Start DTK5 build."
export PATH=%_dqt5_bindir:$PATH
export PKG_CONFIG_PATH=%_dqt5_libdir/pkgconfig:$PKG_CONFIG_PATH
export CMAKE_PREFIX_PATH=%_dqt5_libdir/cmake:$CMAKE_PREFIX_PATH
export CMAKE_LIBRARY_PATH=%_dqt5_libdir:$CMAKE_LIBRARY_PATH
export QTDIR=%_dqt5_prefix
%cmake -B build5 \
  -GNinja \
  -DDTK5=ON \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo \
  -DCMAKE_SKIP_INSTALL_RPATH:BOOL=no \
  -DCMAKE_INSTALL_RPATH=%_dqt5_libdir \
  -DCMAKE_INSTALL_LIBDIR=%_lib \
  -DDTK_VERSION=%version \
  -DLIBRARY_INSTALL_DIR=%_lib \
  -DD_DSG_APP_DATA_FALLBACK=/var/dsg/appdata \
  -DBUILD_WITH_SYSTEMD=ON \
%if_without docs
  -DBUILD_DOCS=OFF \
%endif
  -DMKSPECS_INSTALL_DIR=%_dqt5_archdatadir/mkspecs/modules/ \
  -DFEATURES_INSTALL_DIR=%_dqt5_archdatadir/mkspecs/features/ \
#
cmake --build build5 -j%__nprocs

%install
%DQ6install
DESTDIR=%buildroot cmake --install build5 --verbose

%files
%doc README.md LICENSE CHANGELOG.md
%dir %_libexecdir/dtk5
%dir %_libexecdir/dtk5/DCore/
%_libexecdir/dtk5/DCore/bin/

%files -n lib%{name}5
%_libdir/lib%name.so.5*

%files -n lib%name-devel
%doc docs/Specification.md
%_libdir/lib%name.so
%dir %_includedir/dtk5/
%_includedir/dtk5/DCore/
%_dqt5_archdatadir/mkspecs/modules/qt_lib_dtkcore.pri
%_dqt5_archdatadir/mkspecs/features/dtk_install_dconfig.prf
%_libdir/cmake/DtkCore/
%_libdir/cmake/DtkCMake/
%_libdir/cmake/DtkTools/
%_libdir/cmake/DtkDConfig/
%_pkgconfigdir/dtkcore.pc

%if_with docs
%files doc
%_dqt5_datadir/doc/dtkcore.qch
%endif

%files -n dtk6core
%doc README.md LICENSE CHANGELOG.md
%dir %_libexecdir/dtk6
%dir %_libexecdir/dtk6/DCore/
%_libexecdir/dtk6/DCore/bin/

%files -n libdtk6core6
%_libdir/libdtk6core.so.6*

%files -n libdtk6core-devel
%doc docs/Specification.md
%_libdir/libdtk6core.so
%dir %_includedir/dtk6/
%_includedir/dtk6/DCore/
%_dqt6_mkspecsdir/modules/qt_lib_dtkcore.pri
%_dqt6_mkspecsdir/features/dtk_install_dconfig.prf
%_libdir/cmake/Dtk6Core/
%_libdir/cmake/Dtk6CMake/
%_libdir/cmake/Dtk6Tools/
%_libdir/cmake/Dtk6DConfig/
%_pkgconfigdir/dtk6core.pc

%if_with docs
%files -n dtk6core-doc
%_dqt6_datadir/doc/dtk6core.qch
%endif

%changelog
* Thu Dec 17 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.57-alt1
- New version 6.7.57.

* Thu Dec 10 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.56-alt1
- New version 6.7.56.

* Thu Dec 03 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.55-alt1
- New version 6.7.55.

* Thu Nov 19 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.54-alt1
- New version 6.7.54.

* Thu Nov 12 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.53-alt1
- New version 6.7.53.

* Thu Oct 29 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.52-alt1
- New version 6.7.52.

* Thu Oct 22 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.51-alt1
- New version 6.7.51.

* Tue Sep 29 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.50-alt1
- New version 6.7.50.

* Thu Sep 17 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.49-alt1
- New version 6.7.49.

* Wed Aug 19 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.48-alt1
- New version 6.7.48.

* Wed Jul 29 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.47-alt1
- New version 6.7.47.

* Thu Jul 23 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.46-alt1
- New version 6.7.46.

* Thu Jul 16 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.45-alt1
- New version 6.7.45.

* Thu Jul 02 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.44-alt1
- New version 6.7.44.

* Tue Jun 09 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.43-alt1
- New version 6.7.43.

* Thu May 14 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.41-alt1
- New version 6.7.41.

* Wed Apr 15 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.39-alt1
- New version 6.7.39.

* Thu Feb 26 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.33-alt1
- New version 6.7.33.

* Sun Feb 15 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.31-alt2
- Built on separate libgsettings-qt (no qt5 required).

* Thu Jan 22 2026 Leontiy Volodin <lvol@altlinux.org> 6.7.31-alt1
- New version 6.7.31.
- Unified dtk5 and dtk6 modules.

* Wed Dec 10 2025 Leontiy Volodin <lvol@altlinux.org> 5.7.28-alt1
- New version 5.7.28.

* Fri Nov 07 2025 Leontiy Volodin <lvol@altlinux.org> 5.7.26-alt1
- New version 5.7.26.

* Fri Oct 24 2025 Leontiy Volodin <lvol@altlinux.org> 5.7.24-alt1
- New version 5.7.24.

* Wed Oct 15 2025 Leontiy Volodin <lvol@altlinux.org> 5.7.23-alt1
- New version 5.7.23.

* Tue Jul 22 2025 Leontiy Volodin <lvol@altlinux.org> 5.7.19-alt1
- New version 5.7.19.

* Thu Feb 13 2025 Leontiy Volodin <lvol@altlinux.org> 5.7.9-alt1
- New version 5.7.9.

* Thu Jan 16 2025 Leontiy Volodin <lvol@altlinux.org> 5.7.8-alt1
- New version 5.7.8.
- Added vcs tag.

* Wed Sep 11 2024 Leontiy Volodin <lvol@altlinux.org> 5.6.34-alt1
- New version 5.6.34.

* Mon May 06 2024 Leontiy Volodin <lvol@altlinux.org> 5.6.28-alt1
- New version 5.6.28.
- Built via separate qt5 instead system (ALT #48138).

* Fri Mar 29 2024 Leontiy Volodin <lvol@altlinux.org> 5.6.26-alt1
- New version 5.6.26.

* Wed Mar 20 2024 Leontiy Volodin <lvol@altlinux.org> 5.6.25-alt1
- New version 5.6.25.

* Tue Mar 05 2024 Leontiy Volodin <lvol@altlinux.org> 5.6.22-alt2
- Requires: libqt5-core = %%_qt5_version.

* Tue Jan 16 2024 Leontiy Volodin <lvol@altlinux.org> 5.6.22-alt1
- New version 5.6.22.

* Thu Nov 30 2023 Leontiy Volodin <lvol@altlinux.org> 5.6.20-alt1
- New version 5.6.20.
- Renamed subpackages:
  + libdtk5-core -> libdtkcore5.
  + dtk5-core-devel -> libdtkcore-devel.
  + dtk5-core -> dtkcore.
  + dtk5-core-doc -> dtkcore-doc.

* Fri Mar 10 2023 Leontiy Volodin <lvol@altlinux.org> 5.6.8-alt1
- New version.

* Tue Feb 21 2023 Leontiy Volodin <lvol@altlinux.org> 5.6.6-alt1
- New version.

* Mon Feb 13 2023 Leontiy Volodin <lvol@altlinux.org> 5.6.5-alt1
- New version.
- Fixed underlinked libraries.

* Thu Jan 19 2023 Leontiy Volodin <lvol@altlinux.org> 5.6.4-alt2
- Fixed broken configs.

* Wed Jan 18 2023 Leontiy Volodin <lvol@altlinux.org> 5.6.4-alt1
- New version.

* Mon Dec 19 2022 Leontiy Volodin <lvol@altlinux.org> 5.6.3-alt1
- New version.
- Disabled doc subpackage.

* Fri Dec 02 2022 Leontiy Volodin <lvol@altlinux.org> 5.6.2.2-alt1
- New version.

* Fri Nov 11 2022 Leontiy Volodin <lvol@altlinux.org> 5.6.2.1-alt1
- New version.

* Fri Oct 14 2022 Leontiy Volodin <lvol@altlinux.org> 5.6.2-alt1
- New version.
- Upstream:
  + use cmake instead qmake.

* Wed Jun 08 2022 Leontiy Volodin <lvol@altlinux.org> 5.5.32-alt1
- New version.
- Upstream:
  + chore: dtkcore_config.h miss include some Class.

* Mon May 23 2022 Leontiy Volodin <lvol@altlinux.org> 5.5.31-alt1
- New version.
- Upstream:
  + fix: application crash when dconfig is invalid.
  + fix: DConfig can't find resource.

* Fri Apr 08 2022 Leontiy Volodin <lvol@altlinux.org> 5.5.30-alt1
- New version (5.5.30).

* Tue Feb 08 2022 Leontiy Volodin <lvol@altlinux.org> 5.5.23-alt1
- New version (5.5.23).

* Tue Jul 06 2021 Leontiy Volodin <lvol@altlinux.org> 5.5.17.1-alt1
- New version (5.5.17.1).

* Wed Jun 30 2021 Leontiy Volodin <lvol@altlinux.org> 5.4.17-alt1
- New version (5.4.17).

* Mon May 17 2021 Leontiy Volodin <lvol@altlinux.org> 5.4.15-alt1
- New version (5.4.15) with rpmgs script.

* Thu May 06 2021 Leontiy Volodin <lvol@altlinux.org> 5.4.13-alt2
- Added rpm-build-python3 into BR.

* Thu Apr 08 2021 Leontiy Volodin <lvol@altlinux.org> 5.4.13-alt1
- New version (5.4.13) with rpmgs script.

* Tue Mar 09 2021 Leontiy Volodin <lvol@altlinux.org> 5.4.10-alt1
- New version (5.4.10) with rpmgs script.

* Thu Dec 03 2020 Leontiy Volodin <lvol@altlinux.org> 5.4.0-alt1
- New version (5.4.0) with rpmgs script.

* Mon Nov 30 2020 Leontiy Volodin <lvol@altlinux.org> 5.2.2.16-alt1
- New version (5.2.2.16) with rpmgs script.

* Mon Oct 05 2020 Leontiy Volodin <lvol@altlinux.org> 5.2.2.15-alt1
- New version (5.2.2.15) with rpmgs script.

* Mon Aug 17 2020 Leontiy Volodin <lvol@altlinux.org> 5.2.2.3-alt1
- Initial build for ALT Sisyphus (thanks fedora for this spec).
