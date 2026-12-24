%define gst_api_ver 1.0

Name: clementine
Version: 1.4.11.44
Release: alt1.g83c7d4223
Summary: A music player and library organiser

Group: Sound
License: GPL-3.0-or-later AND GPL-2.0-or-later AND BSL-1.0 AND LGPL-2.0-or-later AND LGPL-2.1-only AND Apache-2.0 AND (LGPL-2.1-only WITH Qt-LGPL-exception-1.1 OR GPL-3.0-only) AND (LGPL-2.1-only WITH Qt-LGPL-exception-1.1 OR LGPL-3.0-only WITH Qt-LGPL-exception-1.1) AND MIT

Url: https://www.clementine-player.org/
Vcs: https://github.com/clementine-player/Clementine/releases/download/%%version/clementine-%%version.tar.xz

Source0: %name-%version.tar.gz
Patch1: 01-fix-version.patch
Patch2: 02-fix-revision-regexp.patch
Patch3: 03-fix-applicationName-type.patch

BuildRequires(pre): rpm-build-licenses
BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: /proc
BuildRequires: boost-devel-headers gcc-c++
BuildRequires: libgio-devel libglew-devel libgpod-devel libmtp-devel
BuildRequires: libtag-devel
BuildRequires: gstreamer%gst_api_ver-devel
BuildRequires: gst-plugins%gst_api_ver-devel
BuildRequires: gstreamer%gst_api_ver-utils
BuildRequires: pkgconfig(gstreamer-tag-%gst_api_ver)
BuildRequires: libchromaprint-devel
# SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER is available since 3.12
BuildRequires: libsqlite3-devel >= 3.12
BuildRequires: libpulseaudio-devel
BuildRequires: pkgconfig(libpng)

BuildRequires: libGL-devel
BuildRequires: libqtsingleapplication-qt6-devel
BuildRequires: pkgconfig(Qt6Core)
BuildRequires: pkgconfig(Qt6Gui)
BuildRequires: pkgconfig(Qt6Widgets)
BuildRequires: pkgconfig(Qt6Concurrent)
BuildRequires: pkgconfig(Qt6Sql)
BuildRequires: pkgconfig(Qt6Network)
BuildRequires: pkgconfig(Qt6Xml)
BuildRequires: pkgconfig(Qt6OpenGL)
BuildRequires: pkgconfig(Qt6OpenGLWidgets)
BuildRequires: pkgconfig(Qt6DBus)
BuildRequires: pkgconfig(Qt6Test)
BuildRequires: pkgconfig(Qt6Core5Compat)
BuildRequires: pkgconfig(Qt6Linguist)

BuildRequires: flex
BuildRequires: libalsa-devel
BuildRequires: libfftw3-devel
BuildRequires: git
# liblastfm isn't a dependency any more - Last.fm scrobbling talks directly
# to the web service API now (src/internet/lastfm/lastfmws.*).
# BuildRequires: libclastfm-devel

BuildRequires: protobuf-compiler
# Enable Google Drive support
BuildRequires: libgoogle-sparsehash
BuildRequires: libavcodec-devel libavformat-devel libpcre-devel
BuildRequires: libprotobuf-devel libcdio-devel
BuildRequires: pkgconfig(libdeflate)
BuildRequires: pkgconfig(libpcre2-8)
BuildRequires: pkgconfig(blkid)
BuildRequires: pkgconfig(bzip2)
BuildRequires: pkgconfig(expat)
BuildRequires: pkgconfig(mount)
BuildRequires: pkgconfig(libbrotlidec)
BuildRequires: pkgconfig(libffi)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(libtiff-4)
BuildRequires: pkgconfig(libusb-1.0)
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(liblzma)
BuildRequires: pkgconfig(libzstd)
BuildRequires: pkgconfig(projectM-4)
BuildRequires: liborc-devel
# Check:
BuildRequires: %_bindir/appstream-util desktop-file-utils

# Clementine crashes without it
Requires: gst-plugins-base%gst_api_ver
Requires: gst-plugins-good%gst_api_ver
Requires: icon-theme-hicolor
Requires: projectm-presets

%description
Clementine is a modern music player and library organiser.
It is inspired by Amarok 1.4, focusing on a fast and easy-to-use interface for
searching and playing your music.

Features include:
  * Search and play your local music library
  * Listen to internet radio from Last.fm, SomaFM, IntergalacticFM, Magnatune,
    Jamendo and Icecast
  * Create smart playlists and dynamic playlists
  * Tabbed playlists, import and export M3U, XSPF, PLS and ASX
  * Visualisations from projectM
  * Lyrics and artist biographies and photos
  * Transcode music into MP3, Ogg Vorbis, Ogg Speex, FLAC or AAC
  * Edit tags on MP3 and OGG files, organise your music
  * Download missing album cover art from Last.fm
  * Cross-platform - works on Windows, Mac OS X and Linux
  * Native desktop notifications on Linux (libnotify) and Mac OS X (Growl)
  * Remote control using a Wii Remote, MPRIS or the command-line
  * Copy music to your iPod, iPhone, MTP or mass-storage USB player
  * Queue manager

%add_python_req_skip clementine

%prep
%setup
%autopatch -p1
%ifarch %e2k
%add_optflags -Winvalid-offsetof
sed -i "s|== Separator|== QChar(Separator)|" \
    ext/libclementine-tagreader/fmpsparser.cpp
%endif

if [ ! -d .git ]; then
    git init
    git config user.email author@example.com
    git config user.name author
    git add .
    git commit -m 'release'
    git tag -a '%version' -m '%version'
fi

%build
%cmake -DUSE_SYSTEM_PROJECTM:BOOL=OFF \
       -DFORCE_GIT_REVISION:STRING=%version.%release \
       -DBUILD_WERROR:BOOL=OFF \
       -DCMAKE_BUILD_TYPE:STRING=Release \
       -DCMAKE_CXX_STANDARD:INT=17 \
       -DCMAKE_POSITION_INDEPENDENT_CODE:BOOL=ON \
       -DUSE_SYSTEM_TAGLIB:BOOL=ON \
       -Wno-author
%cmake_build

%install
%cmakeinstall_std
%find_lang --with-qt %name

%check
desktop-file-validate %buildroot%_desktopdir/org.clementine_player.Clementine.desktop
appstream-util validate-relax --nonet %buildroot%_datadir/metainfo/org.clementine_player.Clementine.appdata.xml

%files -f %name.lang
%doc COPYING Changelog
%_bindir/clementine
%_bindir/clementine-tagreader
%_desktopdir/org.clementine_player.Clementine.desktop
%_datadir/kservices5/*.protocol
%_datadir/metainfo/org.clementine_player.Clementine.appdata.xml
%_datadir/icons/hicolor/*/apps/*.png
%_datadir/icons/hicolor/*/apps/*.svg


%changelog
* Thu Dec 24 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.4.11.44-alt1.g83c7d4223
- Update upstream source to 1.4.11-044-g83c7d4223

* Wed Dec 09 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.4.9-alt1.g7bfc7d4
- Update upstream source to 1.4.9

* Thu Nov 26 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.4.7.6-alt1.g634dabd00
- Update upstream source to 1.4.7-006-g634dabd00

* Mon Nov 02 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.4.4.0-alt1.gab26ea65c
- Update upstream source to 1.4.4

* Mon Oct 12 2026 Vitaly Lipatov <lav@altlinux.ru> 1.4.1.150-alt1.g126edd142.1
- NMU: drop unused libcryptopp-devel from BuildRequires (crypto++ is not used upstream).

* Wed Sep 23 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.150-alt1.g126edd142
- Update upstream source to 1.4.1.150-g126edd142
- Switch to Qt6
- Use bundled libprojectM

* Mon Sep 07 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.106-alt1.ga4b3599ec
- Update upstream source to 1.4.1.106-ga4b3599ec

* Sun Dec 14 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.59-alt1.gebeb3ac61
- Update upstream source to 1.4.1-59-gebeb3ac61

* Sat Oct 18 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.58-alt1.gbae968a2f
- Update upstream source to 1.4.1-58-gbae968a2f
- Change License (Closes: #56437)

* Thu Sep 04 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.50-alt1.ge281c4508
- Update upstream source to 1.4.1-50-ge281c4508

* Mon Aug 18 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.49-alt1.g263b4f7b4
- Update upstream source to 1.4.1-49-g263b4f7b4

* Sun Jul 27 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.48-alt1.g12e851937
- Update upstream source to 1.4.1-48-g12e851937

* Tue Jul 22 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.47-alt1.g488b6416e
- Update upstream source to 1.4.1-47-g488b6416e

* Wed Jul 02 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.45-alt1.g34eb666c0
- Update upstream source to 1.4.1.45-g34eb666c0

* Mon May 19 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.44-alt1.g41bcdca7f
- Update upstream source to 1.4.1-44-g41bcdca7f

* Mon Apr 07 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.38-alt1.g1fc7fe0e1
- Update upstream source to 1.4.1-38-g1fc7fe0e1
- Fix build with cmake 4.0

* Fri Feb 14 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.4.1.32-alt1.git2e6af22d7
- Update upstream source to 1.4.1-32-g2e6af22d7

* Tue Oct 17 2023 Vladimir Didenko <cow@altlinux.org> 1.4.0-alt6.git7b678f26e
- Update upstream source to 1.4.0rc1-901-g7b678f26e
- Remove qt5-sql-sqlite3 from build requires

* Tue Sep 14 2021 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 1.4.0-alt5.git67a947f11
- Fixed build for Elbrus

* Tue Jun 29 2021 Vladimir Didenko <cow@altlinux.org> 1.4.0-alt4.git67a947f11
- Update upstream source to 1.4.0-alt4.git67a947f11
- Build without liblastfm

* Mon Jan 18 2021 Vladimir Didenko <cow@altlinux.org> 1.4.0-alt3.gitf1678fd33
- Update upstream source to 1.4.0rc1-429-gf1678fd33

* Fri Aug 14 2020 Vladimir Didenko <cow@altlinux.org> 1.4.0-alt2.rc1
- Add missed includes to fix build

* Wed Jan 8 2020 Vladimir Didenko <cow@altlinux.org> 1.4.0-alt1.rc1
- New version

* Tue Oct 01 2019 Anton Midyukov <antohami@altlinux.org> 1.3.1-alt9.git88131ec5
- Add mising buildrequires

* Wed Sep 25 2019 Vladimir Didenko <cow@altlinux.org> 1.3.1-alt8.git88131ec5
- Update to the lastest qt5 snapshot (closes: #37261)

* Sun Nov 04 2018 Vitaly Lipatov <lav@altlinux.ru> 1.3.1-alt7.1
- NMU: autorebuild with libcryptopp.so.7

* Sat Jun 09 2018 Vitaly Lipatov <lav@altlinux.ru> 1.3.1-alt7
- NMU: autorebuild with libcryptopp-6.1.0

* Wed Feb 21 2018 Vladimir Didenko <cow@altlinux.org> 1.3.1-alt6
- fix build with gcc7

* Fri Jan 12 2018 Vladimir Didenko <cow@altlinux.org> 1.3.1-alt5
- rebuild with new libcdio

* Sat Dec 09 2017 Vitaly Lipatov <lav@altlinux.ru> 1.3.1-alt4.1
- NMU: autorebuild with libcryptopp-5.6.5

* Sat Dec 09 2017 Vitaly Lipatov <lav@altlinux.ru> 1.3.1-alt4
- apply fix build with chromaprint >= 1.4

* Wed Jun 28 2017 Aleksei Nikiforov <darktemplar@altlinux.org> 1.3.1-alt3
- Fix build with gcc-6

* Tue Dec 27 2016 Vladimir Didenko <cow@altlinux.org> 1.3.1-alt2
- Disable vkontakte support (dropped by vk.com)

* Sat Apr 23 2016 Vladimir Didenko <cow@altlinux.org> 1.3.1-alt1
- Version 1.3.1
- Enable FTS3 at runtime (closes: #31978)

* Thu Feb 4 2016 Vladimir Didenko <cow@altlinux.org> 1.3.0-alt1.rc1
- Version 1.3rc1

* Wed Aug 5 2015 Vladimir Didenko <cow@altlinux.org> 1.2.3-alt5
- rebuilt with new libcdio

* Tue Jul 7 2015 Vladimir Didenko <cow@altlinux.org> 1.2.3-alt4
- git20150522
- build with gstreamer1.0

* Wed Jun 10 2015 Gleb F-Malinovskiy <glebfm@altlinux.org> 1.2.3-alt3.1
- Rebuilt for gcc5 C++11 ABI.

* Thu Feb 12 2015 Vladimir Didenko <cow@altlinux.org> 1.2.3-alt3
- add gst-plugins-base to requires - clementine crashes without it

* Mon Jul 7 2014 Vladimir Didenko <cow@altlinux.org> 1.2.3-alt2
- add vkontakte support (closes: #29522)

* Mon May 19 2014 Vladimir Didenko <cow@altlinux.org> 1.2.3-alt1
- Version 1.2.3

* Mon Feb 24 2014 Vladimir Didenko <cow@altlinux.org> 1.2.2-alt1
- Version 1.2.2

* Fri Dec 13 2013 Vladimir Didenko <cow@altlinux.org> 1.2.1-alt1
- Version 1.2.1

* Wed Oct 17 2013 Vladimir Didenko <cow@altlinux.org> 1.2.0-alt1
- Version 1.2.0

* Wed Oct 16 2013 Gleb F-Malinovskiy <glebfm@altlinux.org> 1.1.1-alt4
- Fixed build with new libav.

* Wed Apr 24 2013 Yuri N. Sedunov <aris@altlinux.org> 1.1.1-alt3
- rebuilt against libimobiledevice.so.4

* Sat Jan 12 2013 Vladimir Didenko <cow@altlinux.org> 1.1.1-alt2
- Enable Google Drive support

* Fri Dec 28 2012 Vladimir Didenko <cow@altlinux.org> 1.1.1-alt1
- Version 1.1.1

* Mon Apr 09 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 1.0.1-alt1
- Version 1.0.1

* Fri Apr 06 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.7.1-alt2.qa2
- Removed -Werror compiler flag
- Fixed build with new glib2

* Mon May 30 2011 Andrey Cherepanov <cas@altlinux.org> 0.7.1-alt2.qa1
- Rebuild for GNOME 3

* Thu May 05 2011 Andrey Cherepanov <cas@altlinux.org> 0.7.1-alt2
- Fix patch name

* Thu May 05 2011 Andrey Cherepanov <cas@altlinux.org> 0.7.1-alt1
- New version 0.7.1

* Thu May 05 2011 Andrey Cherepanov <cas@altlinux.org> 0.6-alt1.svn2877.qa1
- Fix build in Sisyphus (remove nvidia_glx requires)

* Sat Feb 26 2011 Pavel Maleev <rolland@altlinux.org> 0.6-alt1.svn2877
- new version (svn2877)

* Sun Nov 21 2010 Pavel Maleev <rolland@altlinux.org> 0.5-alt1.svn2253
- new version (svn2253)

* Mon Oct 25 2010 Pavel Maleev <rolland@altlinux.org> 0.5-alt1.svn2205
- new version (svn2205)

* Sun Oct 3 2010 Pavel Maleev <rolland@altlinux.org> 0.5-alt1.svn2086
- new version (svn2086)

* Tue Sep 21 2010 Pavel Maleev <rolland@altlinux.org> 0.5-alt1.svn2034
- new version (svn2034)

* Mon Aug 9 2010 Pavel Maleev <rolland@altlinux.org> 0.4-alt1.svn1664
- new version (svn1664)

* Thu Jul 15 2010 Pavel Maleev <rolland@altlinux.org> 0.4-alt1.svn1480
- new version (svn1480)

* Tue Jun 29 2010 Pavel Maleev <rolland@altlinux.org> 0.3-alt1.svn1386
- new version (svn1093)

* Wed Jun 09 2010 Pavel Maleev <rolland@altlinux.org> 0.3-alt1.svn1093
- new version (svn1093)

* Sat May 22 2010 Pavel Maleev <rolland@altlinux.org> 0.3-alt1.svn952
- new version (svn952)

* Tue Apr 13 2010 Pavel Maleev <rolland@altlinux.org> 0.2-alt1.svn673
- new version (svn673)

* Tue Apr 06 2010 Artem Zolochevskiy <azol@altlinux.ru> 0.2-alt1.svn586
- new version (svn586)

* Wed Mar 24 2010 Artem Zolochevskiy <azol@altlinux.ru> 0.2-alt1.svn479
- new version (svn479)

* Sun Mar 14 2010 Artem Zolochevskiy <azol@altlinux.ru> 0.1-alt1.svn370
- new version (svn370)
- fix previous changelog entry (changelog author)

* Sun Mar 01 2010 Artem Zolochevskiy <azol@altlinux.ru> 0.1-alt1.svn285
- initial build for ALT Linux Sisyphus (svn285)
