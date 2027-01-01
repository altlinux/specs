%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}

Name: nelson
Version: 2.0.0
Release: alt1

Summary: The Nelson Programming Language
License: LGPL-3.0 OR GPL-3.0
Group: Sciences/Mathematics
Url: https://nelson-lang.github.io/nelson-website/
Vcs: https://github.com/nelson-lang/nelson

Source: %name-%version.tar
# 1 # mkdir build; cmake -DBUILD_HELP=ON -B build ; cmake --build build -j$(nproc)
# 2 # mkdir -p .gear/.npm/_cacache/ ; meld ~/.npm/_cacache/ .gear/.npm/_cacache/
Source1: npm-cache.tar

Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-build-python3
BuildRequires: rpm-build-nodejs

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: pkgconfig(eigen3)
BuildRequires: pkgconfig(Qt6)
BuildRequires: pkgconfig(Qt6Svg)
BuildRequires: pkgconfig(Qt6Quick)
BuildRequires: pkgconfig(libffi)
BuildRequires: libgif-devel
BuildRequires: libtiff-devel
BuildRequires: libxml2-devel
BuildRequires: pkgconfig(libxslt)
BuildRequires: pkgconfig(openblas)
BuildRequires: pkgconfig(lapack)
BuildRequires: pkgconfig(hdf5)
BuildRequires: pkgconfig(netcdf)
BuildRequires: pkgconfig(arrow)
BuildRequires: pkgconfig(parquet)
BuildRequires: libgomp-devel
BuildRequires: openmpi-devel
BuildRequires: pkgconfig(libzstd)
BuildRequires: pkgconfig(libarchive)
BuildRequires: pkgconfig(libcurl)
BuildRequires: libgit2-devel
BuildRequires: pkgconfig(taglib)
BuildRequires: pkgconfig(alsa)
BuildRequires: pkgconfig(jack)
BuildRequires: pkgconfig(portaudio-2.0)
BuildRequires: pkgconfig(matio)
BuildRequires: pkgconfig(python3)
BuildRequires: pkgconfig(libpcre2-32)
BuildRequires: pkgconfig(libpng)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(sundials)
BuildRequires: pkgconfig(qhullcpp)
BuildRequires: pkgconfig(sndfile)
BuildRequires: pkgconfig(arpack)
BuildRequires: patchelf

BuildRequires: ccache

# NOTE:
#      %%ix86 is not buildable even with -DWITHOUT_WEBVIEW_MODULE=ON
#      full loongarch64 is not buildable because of nflow_gui
ExcludeArch: %ix86 loongarch64 riscv64

Requires: nelson-common

# needed only in some tests
%filter_from_requires /python3(fmpy)/d
%filter_from_requires /python3(fmpy.fmi3)/d
%filter_from_requires /python3(fmpy.ssp.simulation)/d
%filter_from_requires /python3(fmpy.ssp.ssd)/d
# located in macos-only code
%filter_from_requires /^.usr.bin.sed/d

# icons
Requires: libqt6-svg

# various
Requires: /usr/bin/xdg-open
Requires: libwebkit2gtk4.1

%description
Nelson is a powerful, open-source numerical computational language,
developed to provide a comprehensive and intuitive environment for
engineers, scientists, and students. With over 1,200 built-in functions,
Nelson supports a wide range of tasks, from basic algebra to advanced
numerical simulations.

Originally inspired by languages like MATLAB and GNU Octave, Nelson
offers users a lightweight yet feature-rich experience. It is designed
to be easy to learn and use, with an emphasis on performance and
flexibility.

%package devel
Summary: Development files for %name
Group: Development/Other
Requires: %name = %version-%release

%description devel
Nelson is a powerful, open-source numerical computational language,
developed to provide a comprehensive and intuitive environment for
engineers, scientists, and students. With over 1,200 built-in functions,
Nelson supports a wide range of tasks, from basic algebra to advanced
numerical simulations.

Originally inspired by languages like MATLAB and GNU Octave, Nelson
offers users a lightweight yet feature-rich experience. It is designed
to be easy to learn and use, with an emphasis on performance and
flexibility.

This package contains development files for Nelson.

%package common
Summary: Arch-independent files for %name
Group: Development/Other
BuildArch: noarch

%description common
Nelson is a powerful, open-source numerical computational language,
developed to provide a comprehensive and intuitive environment for
engineers, scientists, and students. With over 1,200 built-in functions,
Nelson supports a wide range of tasks, from basic algebra to advanced
numerical simulations.

Originally inspired by languages like MATLAB and GNU Octave, Nelson
offers users a lightweight yet feature-rich experience. It is designed
to be easy to learn and use, with an emphasis on performance and
flexibility.

This package contains arch-independent files of Nelson.

%prep
%setup -a1
%patch -p1
%__subst "s/Categories=.*/Categories=Science;Math;DataVisualization;NumericalAnalysis;/" desktop/io.github.nelson_lang.Nelson.desktop

%build
export GCC_USE_CCACHE=1

export npm_config_cache="$PWD/.npm"
export npm_config_offline=true
export npm_config_audit=false
export npm_config_fund=false
export npm_config_update_notifier=false

%cmake \
       -DCMAKE_BUILD_TYPE=Release \
       -DQTDIR=%_libdir/qt6 \
       -DBUILD_HELP=ON
%cmake_build

%install
sed -i 's|"${CMAKE_INSTALL_PREFIX}/share/Nelson/temp"|"%buildroot%prefix/share/Nelson/temp"|' %_cmake__builddir/cmake_install.cmake

%cmake_install

patchelf %buildroot%_libdir/Nelson/*.so* --add-rpath %_libdir/Nelson

patchelf %buildroot%_bindir/nelson*-exec  --add-rpath %_libdir/Nelson
patchelf %buildroot%_bindir/nelson-format --add-rpath %_libdir/Nelson
patchelf %buildroot%_bindir/nelson-lint   --add-rpath %_libdir/Nelson
patchelf %buildroot%_bindir/nelson-lsp    --add-rpath %_libdir/Nelson
patchelf %buildroot%_bindir/nelson_f2c    --add-rpath %_libdir/Nelson

%files
%_bindir/nelson
%_bindir/nelson-adv-cli
%_bindir/nelson-adv-cli-exec
%_bindir/nelson-app
%_bindir/nelson-cli
%_bindir/nelson-cli-exec
%_bindir/nelson-format
%_bindir/nelson-gui
%_bindir/nelson-gui-exec
%_bindir/nelson-lint
%_bindir/nelson-lsp
%_bindir/nelson-runtime-installer
%_bindir/nelson-webview
%_bindir/nelson-webview-exec
%_bindir/nelson_f2c
%_bindir/nelsonc
%_desktopdir/io.github.nelson_lang.Nelson.desktop
%dir %_libdir/Nelson
%_libdir/Nelson/*
%_iconsdir/hicolor/*/apps/nelson.png
%_datadir/metainfo/io.github.nelson_lang.Nelson.appdata.xml
%_datadir/mime/packages/io.github.nelson_lang.Nelson.xml

%files common
%dir %_datadir/Nelson
%_datadir/Nelson/*

%files devel
%dir %_includedir/Nelson
%_includedir/Nelson/*
%exclude %dir %_includedir/xlnt
%exclude %_includedir/xlnt/*
%dir %_libdir/cmake/Nelson
%_libdir/cmake/Nelson/*
%exclude %dir %_libdir/cmake/xlnt
%exclude %_libdir/cmake/xlnt/*
%exclude %_libdir/libxlnt.a
%exclude %_pkgconfigdir/xlnt.pc

%changelog
* Fri Jan 01 2027 Nikolay Strelkov <snk@altlinux.org> 2.0.0-alt1
- New version 2.0.0.

* Sun Nov 01 2026 Nikolay Strelkov <snk@altlinux.org> 1.17.0-alt5
- Spec refined.

* Sat Aug 01 2026 Nikolay Strelkov <snk@altlinux.org> 1.17.0-alt4
- Include loongarch64 since liblapacke is now available.

* Mon Jul 13 2026 Nikolay Strelkov <snk@altlinux.org> 1.17.0-alt3
- Build with help.

* Mon Jun 01 2026 Nikolay Strelkov <snk@altlinux.org> 1.17.0-alt2
- Exclude loongarch64 as not buildable because of missed liblapacke.
- Move arch-independent files to -common subpackage.
- Applied repocop fix for freedesktop-desktop.

* Sun May 31 2026 Nikolay Strelkov <snk@altlinux.org> 1.17.0-alt1
- Initial build for Sisyphus
