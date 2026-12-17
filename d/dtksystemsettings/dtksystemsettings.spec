%def_disable clang
%def_without docs

%define sover 6
%define soname dtk6systemsettings

Name: dtksystemsettings
Version: 6.6.22
Release: alt1

Summary: Deepin tool kit systemsettings modules

License: LGPL-3.0-or-later
Group: Graphical desktop/Other
Url: https://github.com/linuxdeepin/dtksystemsettings
VCS: https://github.com/linuxdeepin/dtksystemsettings

# Source-url: https://github.com/linuxdeepin/dtksystemsettings/archive/%version/%name-%version.tar.gz
Source: %name-%version.tar
Patch: %name-%version-%release.patch

Provides: dtk6systemsettings = %EVR
Obsoletes: dtk6systemsettings < %EVR

BuildRequires(pre): rpm-build-ninja rpm-macros-dqt6
BuildRequires: cmake dqt6-base-devel dtk6-common-devel libdtk6core-devel
%if_with docs
BuildRequires: dqt6-tools-devel doxygen texlive-dist
%endif
%if_enabled clang
BuildRequires: clang-devel lld-devel
%else
BuildRequires: gcc-c++
%endif

%description
%summary.

%package -n lib%soname%sover
Summary: Libraries for %name
Group: System/Libraries

%description -n lib%soname%sover
Deepin tool kit log modules.
Libraries for %name.

%package -n lib%soname-devel
Summary: Development package for %name
Group: Development/KDE and QT
Provides: dtk6-log-devel = %EVR
Obsoletes: dtk6-log-devel < %EVR

%description -n lib%soname-devel
Header files and libraries for %name.

%prep
%setup
%patch -p1

%build
%if_enabled clang
export CC=clang CXX=clang++ LDFLAGS="-fuse-ld=lld $LDFLAGS"
%endif
%DQ6build \
  -DDTK5=OFF \
  -DDTK_VERSION=6 \
  -DMKSPECS_INSTALL_DIR=%_dqt6_mkspecsdir/modules

%install
%DQ6install

%files -n lib%soname%sover
%doc README.md LICENSE*
%_libdir/lib%soname.so.%{sover}*

%files -n lib%soname-devel
%_libdir/lib%soname.so
%dir %_includedir/dtk6/
%dir %_includedir/dtk6/DSystemSettings/
%_includedir/dtk6/DSystemSettings/*
%dir %_libdir/cmake/Dtk6SystemSettings/
%_libdir/cmake/Dtk6SystemSettings/*.cmake
%_pkgconfigdir/%soname.pc
%_dqt6_mkspecsdir/modules/qt_lib_dtk6systemsettings.pri

%changelog
* Thu Dec 17 2026 Leontiy Volodin <lvol@altlinux.org> 6.6.22-alt1
- New version 6.6.22.
- Switched from dtk6systemsettings to dtksystemsettings repo.

* Mon Dec 30 2024 Leontiy Volodin <lvol@altlinux.org> 6.0.2-alt1
- Initial build for ALT Sisyphus.
