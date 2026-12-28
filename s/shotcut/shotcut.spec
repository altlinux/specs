# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

%define _vstring %(echo %{version} |tr -d ".")

Name: shotcut
Version: 26.12.26
Release: alt1
Summary: A free, open source, cross-platform video editor
Summary(ru_RU.UTF-8): Свободный кросс-платформенный видеоредактор
License: GPL-3.0-or-later
Group: Video
Url: https://www.shotcut.org
VCS: https://github.com/mltframework/shotcut.git

ExcludeArch: armh

Source: %name-%version.tar

BuildRequires(pre): cmake
BuildRequires: gcc-c++
BuildRequires: desktop-file-utils
BuildRequires: libappstream-glib
BuildRequires: pkgconfig(Qt6Charts)
BuildRequires: pkgconfig(Qt6Concurrent)
BuildRequires: pkgconfig(Qt6Core)
BuildRequires: pkgconfig(Qt6Gui)
BuildRequires: pkgconfig(Qt6Qml)
BuildRequires: pkgconfig(Qt6Multimedia)
BuildRequires: pkgconfig(Qt6Network)
BuildRequires: pkgconfig(Qt6OpenGL)
BuildRequires: pkgconfig(Qt6PrintSupport)
BuildRequires: pkgconfig(Qt6Quick)
BuildRequires: pkgconfig(Qt6WebSockets)
BuildRequires: pkgconfig(Qt6Xml)
BuildRequires: pkgconfig(Qt6Sql)
BuildRequires: pkgconfig(Qt6UiTools)
BuildRequires: qt6-linguist
BuildRequires: mlt7xx-devel
BuildRequires: pkgconfig(mlt-framework-7)
BuildRequires: libx264-devel
BuildRequires: pkgconfig(sdl2)
BuildRequires: ImageMagick-tools
BuildRequires: qt6-declarative-devel
BuildRequires: qt6-tools-devel
BuildRequires: qt6-imageformats
BuildRequires: libfftw3-devel

Requires: %name-data = %version
Requires: mlt-utils
Requires: gst-plugins-bad1.0
Requires: frei0r-plugins
Requires: ladspa_sdk
Requires: lame
Requires: ffmpeg ffprobe ffplay
Requires: libSDL2
# see bug 34876
Requires: libqt6-quickcontrols2
# see bug 34877
Requires: qt6-5compat
# Needed for timeline
Requires: libqt6-sql qt6-declarative
Requires: mlt-qt6

Provides: %name-data = %EVR
Obsoletes: %name-data < %EVR

%description
These are all currently implemented features:
 * supports oodles of audio and video formats and codecs;
 * supports many image formats as image sequences;
 * no import required - native editing;
 * frame-accurate seeking for many formats;
 * multi-format timeline;
 * screen capture (Linux only) including background capture;
 * webcam capture (Linux only);
 * audio capture (Linux only; PulseAudio, JACK, or ALSA);
 * network stream playback (HTTP, HLS, RTMP, RTSP, MMS, UDP);
 * frei0r video generator plugins (e.g. color bars and plasma);
 * Blackmagic Design SDI and HDMI for input and preview monitoring;
 * JACK transport sync;
 * deinterlacing;
 * detailed media properties panel;
 * recent files panel with search;
 * drag-n-drop files from file manager;
 * save and load trimmed clip as MLT XML file;
 * load and play complex MLT XML file as a clip;
 * audio signal level meter;
 * volume control;
 * scrubbing and transport control;
 * flexible UI through dock-able panels;
 * encode/transcode to a variety of formats and codecs;
 * capture (record);
 * stream (encode to IP) files and any capture source;
 * batch encoding with job control;
 * MLT XML playlists;
 * unlimited undo and redo for playlist edits;
 * connect to Melted servers over MVCP TCP protocol;
 * control the transport playback of Melted units;
 * edit Melted playlists including support for undo/redo;
 * OpenGL GPU-based image processing;
 * multi-core parallel image processing when not using GPU;
 * video filters;
 * audio filters;
 * 3-way color wheels for color correction and grading;
 * eye dropper tool to pick neutral color for white balancing;
 * HTML5 (sans audio and video) as video source and filters;
 * Leap Motion for jog/shuttle control;
 * DeckLink SDI keyer output - internal or external;
 * UI themes/skins: native-OS look and custom dark and light;
 * control video zoom in the player.

%prep
%setup

%ifarch %e2k
sed -i '/ createIndex([^,()]*, [^,()]*, (int)0);$/s/(int)0/(quintptr)0/' \
  src/models/{actions,alignclips,markers,resource}model.cpp
%endif

# Postmortem debugging tools for MinGW.
rm -rf drmingw

%build
%cmake -DCMAKE_INSTALL_LIBDIR=%_lib \
       -DSHOTCUT_VERSION="%version"
%cmake_build

%install
%cmake_install
chmod a+x %buildroot/%_datadir/shotcut/qml/export-edl/rebuild.sh

for i in 16 32 48; do
    mkdir -p %buildroot/%_iconsdir/hicolor/"$i"x"$i"/apps
    convert icons/%name-logo-64.png -resize "$i"x"$i" \
    %buildroot/%_iconsdir/hicolor/"$i"x"$i"/apps/org.shotcut.Shotcut.png
done

%files
%doc COPYING README.md
%_bindir/%name
%_libdir/*.so*
%_datadir/%name
%_desktopdir/org.shotcut.Shotcut.desktop
%_iconsdir/hicolor/*/apps/org.shotcut.Shotcut.png
%_datadir/mime/packages/org.shotcut.Shotcut.xml
%_datadir/metainfo/org.shotcut.Shotcut.metainfo.xml
%_man1dir/*

%changelog
* Mon Dec 28 2026 Andrey Cherepanov <cas@altlinux.org> 26.12.26-alt1
- New version.

* Mon Nov 16 2026 Andrey Cherepanov <cas@altlinux.org> 26.11.15-alt1
- New version.

* Sat Oct 31 2026 Andrey Cherepanov <cas@altlinux.org> 26.10.30-alt1
- New version.

* Tue Sep 29 2026 Andrey Cherepanov <cas@altlinux.org> 26.9.27-alt1
- New version.

* Mon Sep 07 2026 Andrey Cherepanov <cas@altlinux.org> 26.9.6-alt1
- New version.

* Sat Aug 01 2026 Andrey Cherepanov <cas@altlinux.org> 26.8.1-alt1
- New version.

* Thu Jul 16 2026 Andrey Cherepanov <cas@altlinux.org> 26.7.16-alt1
- New version.

* Fri Jun 26 2026 Andrey Cherepanov <cas@altlinux.org> 26.6.25-alt1
- New version.

* Tue Jun 02 2026 Andrey Cherepanov <cas@altlinux.org> 26.6.1-alt1
- New version.

* Fri May 01 2026 Andrey Cherepanov <cas@altlinux.org> 26.4.30-alt1
- New version.

* Thu Apr 30 2026 Andrey Cherepanov <cas@altlinux.org> 26.4.29-alt1
- New version.

* Tue Apr 07 2026 Andrey Cherepanov <cas@altlinux.org> 26.4.6-alt2
- Required mlt-qt6 (ALT #58383).

* Tue Apr 07 2026 Andrey Cherepanov <cas@altlinux.org> 26.4.6-alt1
- New version.

* Fri Feb 27 2026 Andrey Cherepanov <cas@altlinux.org> 26.2.26-alt1
- New version.

* Tue Feb 17 2026 Andrey Cherepanov <cas@altlinux.org> 26.2.16-alt1
- New version.

* Sat Jan 31 2026 Andrey Cherepanov <cas@altlinux.org> 26.1.30-alt1
- New version.

* Sat Jan 17 2026 Andrey Cherepanov <cas@altlinux.org> 26.1.16-alt1
- New version.

* Wed Jan 14 2026 Andrey Cherepanov <cas@altlinux.org> 25.12.31-alt1
- New version.

* Wed Dec 17 2025 Anton Midyukov <antohami@altlinux.org> 25.12.2-alt2
- org.shotcut.Shotcut.desktop: add russian translations.

* Wed Dec 03 2025 Andrey Cherepanov <cas@altlinux.org> 25.12.2-alt1
- New version.

* Sat Nov 01 2025 Andrey Cherepanov <cas@altlinux.org> 25.10.31-alt1
- New version.

* Thu Oct 30 2025 Andrey Cherepanov <cas@altlinux.org> 25.10.29-alt1
- New version.

* Fri Oct 10 2025 Andrey Cherepanov <cas@altlinux.org> 25.10.9-alt1
- New version.

* Sun Aug 17 2025 Andrey Cherepanov <cas@altlinux.org> 25.08.16-alt1
- New version.

* Sun Aug 03 2025 Andrey Cherepanov <cas@altlinux.org> 25.07.31-alt1
- New version.

* Sun Jul 27 2025 Andrey Cherepanov <cas@altlinux.org> 25.07.26-alt1
- New version.

* Thu Jul 24 2025 Andrey Cherepanov <cas@altlinux.org> 25.07.16-alt1
- New version.

* Fri Apr 25 2025 Andrey Cherepanov <cas@altlinux.org> 25.04.25-alt1
- New version.

* Sun Mar 30 2025 Andrey Cherepanov <cas@altlinux.org> 25.03.29-alt1
- New version.

* Fri Mar 14 2025 Andrey Cherepanov <cas@altlinux.org> 25.03.13-alt1
- New version.

* Thu Mar 13 2025 Andrey Cherepanov <cas@altlinux.org> 25.03.12-alt1
- New version.

* Thu Feb 20 2025 Anton Midyukov <antohami@altlinux.org> 25.01.25-alt2
- NMU:
  - Clean Packager tag
  - Convert License tag to SPDX format
  - Update Url
  - Add VCS tag.

* Sun Jan 26 2025 Andrey Cherepanov <cas@altlinux.org> 25.01.25-alt1
- New version.

* Mon Jan 06 2025 Andrey Cherepanov <cas@altlinux.org> 25.01.05-alt1
- New version.

* Sat Jan 04 2025 Andrey Cherepanov <cas@altlinux.org> 25.01.03-alt1
- New version.

* Mon Nov 18 2024 Andrey Cherepanov <cas@altlinux.org> 24.11.17-alt1
- New version.

* Wed Oct 30 2024 Andrey Cherepanov <cas@altlinux.org> 24.10.29-alt1
- New version.

* Tue Oct 29 2024 Andrey Cherepanov <cas@altlinux.org> 24.10.28-alt1
- New version.

* Mon Oct 14 2024 Andrey Cherepanov <cas@altlinux.org> 24.10.13-alt1
- New version.

* Wed Sep 25 2024 Andrey Cherepanov <cas@altlinux.org> 24.09.19-alt1
- New version.

* Sat Sep 14 2024 Andrey Cherepanov <cas@altlinux.org> 24.09.13-alt1
- New version.

* Fri Aug 30 2024 Andrey Cherepanov <cas@altlinux.org> 24.08.29-alt1
- New version.

* Thu Aug 29 2024 Andrey Cherepanov <cas@altlinux.org> 24.08.28-alt1
- New version.

* Mon Aug 19 2024 Andrey Cherepanov <cas@altlinux.org> 24.08.17-alt1
- New version.

* Tue Aug 13 2024 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 24.08.03-alt2
- Fixed build for Elbrus.

* Sat Aug 03 2024 Andrey Cherepanov <cas@altlinux.org> 24.08.03-alt1
- New version.

* Thu Jun 27 2024 Andrey Cherepanov <cas@altlinux.org> 24.06.26-alt1
- New version.

* Mon Jun 03 2024 Andrey Cherepanov <cas@altlinux.org> 24.06.02-alt1
- New version.

* Mon Apr 29 2024 Andrey Cherepanov <cas@altlinux.org> 24.04.28-alt1
- New version.

* Thu Apr 18 2024 Andrey Cherepanov <cas@altlinux.org> 24.04.13-alt1
- New version.

* Fri Mar 01 2024 Andrey Cherepanov <cas@altlinux.org> 24.02.29-alt1
- New version.

* Mon Feb 19 2024 Andrey Cherepanov <cas@altlinux.org> 24.02.19-alt1
- New version.

* Mon Feb 19 2024 Andrey Cherepanov <cas@altlinux.org> 24.02.18-alt1
- New version.

* Thu Feb 01 2024 Andrey Cherepanov <cas@altlinux.org> 24.01.31-alt1
- New version.

* Mon Jan 29 2024 Andrey Cherepanov <cas@altlinux.org> 24.01.28-alt1
- New version.

* Sun Jan 14 2024 Andrey Cherepanov <cas@altlinux.org> 24.01.13-alt1
- New version.

* Fri Jan 05 2024 Andrey Cherepanov <cas@altlinux.org> 23.12.15-alt1
- New version (ALT #48666).

* Wed Sep 20 2023 Ivan A. Melnikov <iv@altlinux.org> 23.07.08-alt1.1
- NMU: Avoid build dependency on mlt 6.

* Sun Jul 09 2023 Andrey Cherepanov <cas@altlinux.org> 23.07.08-alt1
- New version.

* Thu Jun 15 2023 Andrey Cherepanov <cas@altlinux.org> 23.06.14-alt1
- New version.

* Mon May 15 2023 Andrey Cherepanov <cas@altlinux.org> 23.05.14-alt1
- New version.

* Mon May 08 2023 Andrey Cherepanov <cas@altlinux.org> 23.05.07-alt1
- New version.

* Fri Apr 21 2023 Andrey Cherepanov <cas@altlinux.org> 23.04.20-alt1
- New version.

* Mon Apr 10 2023 Leonid Znamenok <respublica@altlinux.org> 23.04.03-alt1
- New version 23.04.03.
- Updated to QT 6

* Tue Dec 27 2022 Andrey Cherepanov <cas@altlinux.org> 22.12.21-alt1
- New version.

* Thu Dec 01 2022 Andrey Cherepanov <cas@altlinux.org> 22.11.25-alt2
- Used real Shotcut version from tag (ALT #44180).

* Mon Nov 28 2022 Andrey Cherepanov <cas@altlinux.org> 22.11.25-alt1
- New version.

* Sun Oct 30 2022 Andrey Cherepanov <cas@altlinux.org> 22.10.25-alt1
- New version.

* Tue Sep 27 2022 Andrey Cherepanov <cas@altlinux.org> 22.09.23-alt1
- New version.

* Fri Sep 02 2022 Andrey Cherepanov <cas@altlinux.org> 22.09.01-alt1
- New version.

* Sun Aug 21 2022 Andrey Cherepanov <cas@altlinux.org> 22.06.23-alt1
- New version (ALT #42375).
- Joined %name-data in main package.

* Thu Oct 01 2020 Sergey V Turchin <zerg@altlinux.org> 20.09.27-alt1
- new version

* Mon Feb 17 2020 Fr. Br. George <george@altlinux.ru> 20.02.02-alt1
- new version 20.02.02

* Wed Oct 03 2018 Fr. Br. George <george@altlinux.ru> 18.10.01-alt1
- new version 18.10.01

* Tue Jul 03 2018 Anton Midyukov <antohami@altlinux.org> 18.06.02-alt1
- new version 18.07
- unpackaged files in buildroot should terminate build
- update from git
- disabled autoupdate check

* Sat May 05 2018 Anton Midyukov <antohami@altlinux.org> 18.04-alt3
- Added missing requires qt5-quickcontrols
- Added missing requires qt5-graphicaleffects

* Fri Apr 20 2018 Anton Midyukov <antohami@altlinux.org> 18.04-alt2
- Update buildrequires and requires
- Added shotcut.appdata.xml

* Sat Apr 07 2018 Cronbuild Service <cronbuild@altlinux.org> 18.04-alt1
- repocop cronbuild 20180407. At your service.

* Mon Mar 19 2018 Fr. Br. George <george@altlinux.ru> 18.03-alt2
- Patch "/bin/nice" location
- Use native .desktop
- Added missing requires ff* and melt binaries

* Sun Mar 04 2018 Cronbuild Service <cronbuild@altlinux.org> 18.03-alt1
- new version (18.03) with rpmgs script

* Tue Feb 13 2018 Cronbuild Service <cronbuild@altlinux.org> 18.02-alt1
- repocop cronbuild 20180213. At your service.

* Sun Jan 28 2018 Anton Midyukov <antohami@altlinux.org> 18.01-alt2
- Added missing requires libSDL2
- Fix make install

* Tue Jan 02 2018 Cronbuild Service <cronbuild@altlinux.org> 18.01-alt1
- new version (18.01) with rpmgs script

* Wed Dec 06 2017 Cronbuild Service <cronbuild@altlinux.org> 17.12-alt1
- new version (17.12) with rpmgs script

* Tue Nov 07 2017 Cronbuild Service <cronbuild@altlinux.org> 17.11-alt1
- repocop cronbuild 20171107. At your service.

* Sat Oct 07 2017 Cronbuild Service <cronbuild@altlinux.org> 17.10-alt1
- repocop cronbuild 20171007. At your service.

* Fri Sep 01 2017 Cronbuild Service <cronbuild@altlinux.org> 17.09-alt1
- repocop cronbuild 20170901. At your service.

* Sat Aug 05 2017 Cronbuild Service <cronbuild@altlinux.org> 17.08-alt1
- new version (17.08) with rpmgs script

* Sat Jul 08 2017 Cronbuild Service <cronbuild@altlinux.org> 17.07-alt1
- repocop cronbuild 20170708. At your service.

* Sat Jun 03 2017 Cronbuild Service <cronbuild@altlinux.org> 17.06-alt1
- new version (17.06) with rpmgs script

* Sat May 06 2017 Cronbuild Service <cronbuild@altlinux.org> 17.05-alt1
- new version (17.05) with rpmgs script

* Sat Apr 01 2017 Cronbuild Service <cronbuild@altlinux.org> 17.04-alt1
- repocop cronbuild 20170401. At your service.

* Sat Mar 04 2017 Cronbuild Service <cronbuild@altlinux.org> 17.03-alt1
- new version (17.03) with rpmgs script

* Fri Feb 17 2017 Anton Midyukov <antohami@altlinux.org> 17.02-alt1
- new version (17.02) with rpmgs script

* Thu Jan 05 2017 Anton Midyukov <antohami@altlinux.org> 17.01-alt1
- new version (17.01) with rpmgs script

* Wed Dec 07 2016 Anton Midyukov <antohami@altlinux.org> 16.12-alt1
- new version (16.12) with rpmgs script

* Thu Nov 10 2016 Anton Midyukov <antohami@altlinux.org> 16.11-alt1
- new version (16.11) with rpmgs script

* Sat Sep 17 2016 Anton Midyukov <antohami@altlinux.org> 16.09-alt1
- New version 16.09

* Sat Jul 02 2016 Anton Midyukov <antohami@altlinux.org> 16.07-alt1
- New version 16.07-alt1

* Sun Jun 12 2016 Anton Midyukov <antohami@altlinux.org> 16.06-alt1
- New version.

* Wed Mar 02 2016 Anton Midyukov <antohami@altlinux.org> 16.03-alt1
- New version.

* Fri Jan 08 2016 Anton Midyukov <antohami@altlinux.org> 16.01-alt1
- Initial build for ALT Linux Sisyphus
