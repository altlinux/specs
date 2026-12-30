%define repo dde-wlroots

%def_disable clang

Name: deepin-wlroots
Version: 0.20.2.4
Release: alt1

Summary: A statically linked wlroots for treeland and waylib

License: MIT
Group: System/Configuration/Other
URL: https://github.com/linuxdeepin/dde-wlroots
VCS: https://github.com/linuxdeepin/dde-wlroots

# Source-url: https://github.com/linuxdeepin/dde-wlroots/archive/%version/dde-wlroots-%version.tar.xz
Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-dqt6 rpm-build-ninja
BuildRequires: cmake libwayland-server-devel libdrm-devel libxkbcommon-devel libpixman-devel wayland-protocols libwayland-client-devel libudev-devel libseat1-devel libdisplay-info-devel hwdata-devel libliftoff-devel libinput-devel libxcb-devel libxcb-render-util-devel libglvnd-devel libgbm-devel libvulkan-devel glslang liblcms2-devel xorg-xwayland-devel libxcbutil-icccm-devel libxcbutil-errors-devel
%if_enabled clang
BuildRequires: clang-devel lld-devel
%else
BuildRequires: gcc-c++ 
%endif

%description
A statically linked build of wlroots 0.20.2,
packaged for treeland and waylib.

%package common
Summary: Common files for %name
Group: System/Configuration/Other
BuildArch: noarch

%description common
This package provides common files for %name.

%package -n lib%repo-devel
Summary: Development files for %name
Group: Development/C++
Provides: lib%name-devel
Provides: libdwaylib-wlroots-devel = %EVR
Obsoletes: libdwaylib-wlroots-devel < %EVR

%description -n lib%repo-devel
This package provides development files for %name.

%prep
%setup
%patch -p1

%build
# see README.md
%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}
%if_enabled clang
%define optflags_lto -flto=thin
export CC=clang
export CXX=clang++
export LDFLAGS="-fuse-ld=lld $LDFLAGS"
%endif
%cmake \
  -DCMAKE_INSTALL_INCLUDEDIR=%_dqt6_headerdir
%cmake_build

%install
%cmake_install

%files common
%doc LICENSE README.md debian/changelog

%files -n lib%repo-devel
%_libdir/lib%repo.a
%_dqt6_headerdir/wlr*.h
%_dqt6_headerdir/wlr/
%_pkgconfigdir/%repo.pc

%changelog
* Wed Dec 30 2026 Leontiy Volodin <lvol@altlinux.org> 0.20.2.4-alt1
- New version 0.20.2.4.

* Thu Dec 17 2026 Leontiy Volodin <lvol@altlinux.org> 0.20.2.3-alt1
- New version 0.20.2.3.

* Tue Dec 15 2026 Leontiy Volodin <lvol@altlinux.org> 0.20.2.2-alt1
- Initial build for ALT Sisyphus (for treeland).
