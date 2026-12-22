Name: libresprite
Version: 1.3
Release: alt2

Summary: Animated sprite editor and pixel art tool
License: GPL-2.0-only
Group: Graphics
Url: https://github.com/LibreSprite/LibreSprite

# Source has git submodules, repacked together (see .gear/rules)
# Source-url: https://github.com/LibreSprite/LibreSprite.git
Source: %name-%version.tar

# https://github.com/LibreSprite/LibreSprite/commit/b039598b45163a42469b660c9a179459cc753971
Patch1: libresprite-1.3-dialog-id.patch
# part of https://github.com/LibreSprite/LibreSprite/commit/f0dbc3df9f2b620cf82c9c967a05c02ef631a9c9
Patch2: libresprite-1.3-storage-domain.patch
# simplified from https://github.com/LibreSprite/LibreSprite/commit/2c9f344f653ea248e7b90ccd84d4426df204005b
Patch3: libresprite-1.3-script-path.patch
# part of https://github.com/LibreSprite/LibreSprite/commit/06d6011c882a97aa1d3236e0c47af5ff70ac7585
Patch4: libresprite-1.3-dialog-from-event.patch
# not for upstream: ai.js was removed after 1.3
Patch5: libresprite-1.3-ai-easydiffusion.patch
# for upstream
Patch6: libresprite-1.3-script-messages.patch
Patch7: libresprite-1.3-voxel-redraw.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++
BuildRequires: libcurl-devel
BuildRequires: libfreetype-devel
BuildRequires: libgif-devel
BuildRequires: libjpeg-devel
BuildRequires: libpng-devel
BuildRequires: libpixman-devel
BuildRequires: libtinyxml2-devel
BuildRequires: libwebp-devel
BuildRequires: libarchive-devel
BuildRequires: zlib-devel
BuildRequires: libSDL2-devel
BuildRequires: libSDL2_image-devel
BuildRequires: libX11-devel
BuildRequires: libXcursor-devel
BuildRequires: libXext-devel
BuildRequires: libXi-devel

%description
LibreSprite is a free and open source program for creating and animating
your sprites. It is a fork of the last GPLv2 commit of Aseprite.

Features:
 * Create 2D animations for games, including sprites, textures and patterns.
 * Pixel-art tools such as drawing tools, color palettes, animation timeline,
   onion skinning and export options.
 * Load and save sequences of PNG files and GIF animations, as well as other
   file formats.

%prep
%setup
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1

%build
%cmake \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DWITH_DESKTOP_INTEGRATION=ON \
    -DWITH_WEBP_SUPPORT=ON \
    -DUSE_SHARED_PIXMAN=ON \
    -DUSE_SHARED_LIBWEBP=ON \
    -DUSE_SHARED_CURL=ON \
    -DUSE_SHARED_GIFLIB=ON \
    -DUSE_SHARED_JPEGLIB=ON \
    -DUSE_SHARED_ZLIB=ON \
    -DUSE_SHARED_LIBPNG=ON \
    -DUSE_SHARED_LIBLOADPNG=OFF \
    -DUSE_SHARED_TINYXML=ON \
    -DUSE_SHARED_SDL2=ON \
    -DUSE_SDL2_BACKEND=ON \
    -DUSE_SHARED_FREETYPE=ON \
    -DENABLE_UPDATER=OFF
%cmake_build

%install
%cmakeinstall_std

# ALT provides the shell as /bin/sh, not /usr/bin/sh
subst 's|^#!/usr/bin/sh|#!/bin/sh|' %buildroot%_bindir/libresprite-thumbnailer

%files
%doc README.md LICENSE.txt
%_bindir/libresprite
%_bindir/libresprite-thumbnailer
%_datadir/libresprite/
%_desktopdir/*.desktop
%_iconsdir/hicolor/*/apps/libresprite.png
%_datadir/metainfo/*.metainfo.xml
%_datadir/mime/packages/aseprite.xml
%_datadir/thumbnailers/libresprite.thumbnailer

%changelog
* Tue Dec 22 2026 Vitaly Lipatov <lav@altlinux.ru> 1.3-alt2
- fix dialogs, events and entry values of scripts, Heightmap.js and Voxel.js
  work again (closes: #60073)
- ai.js: support the current EasyDiffusion API (closes: #60076)
- ai.js: do not show a model button without a name (closes: #60079)
- replace BuildRequires: cmake with rpm-build-cmake

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 1.3-alt1
- new version 1.3

* Fri Jun 26 2026 Vitaly Lipatov <lav@altlinux.ru> 1.2-alt1
- initial build for ALT Sisyphus (the free GPLv2 fork of Aseprite)
