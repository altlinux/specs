# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

Name: vcmi
Version: 1.8.0
Release: alt1

Summary: Open-source project aiming to reimplement HMM3:WoG game engine
License: GPL-2.0-or-later AND Zlib
Group: Games/Strategy

URL: https://vcmi.eu
VCS: https://github.com/vcmi/vcmi

Source0: %name-%version.tar
Source1: innoextract.tar
Patch: %name-%version-%release.patch
Patch2000: %name-e2k.patch

# Currently only luajit compiles with VCMI
ExclusiveArch: %luajit_arches

# for %%luajit_arches macro
BuildRequires(pre): rpm-macros-luajit
BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake gcc-c++
BuildRequires: doxygen
BuildRequires: boost-devel
BuildRequires: boost-filesystem-devel
BuildRequires: boost-locale-devel
BuildRequires: boost-program_options-devel
BuildRequires: boost-asio-devel
BuildRequires: boost-interprocess-devel
BuildRequires: boost-geometry-devel
BuildRequires: boost-beast-devel
BuildRequires: pkgconfig(libavcodec)
BuildRequires: pkgconfig(libavdevice)
BuildRequires: pkgconfig(libavformat)
BuildRequires: pkgconfig(libavutil)
BuildRequires: pkgconfig(libswscale)
BuildRequires: pkgconfig(libswresample)
BuildRequires: pkgconfig(libavfilter)
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(minizip)
BuildRequires: pkgconfig(Qt6Network)
BuildRequires: pkgconfig(Qt6Widgets)
BuildRequires: pkgconfig(Qt6Svg)
BuildRequires: pkgconfig(sdl2)
BuildRequires: pkgconfig(SDL2_image)
BuildRequires: pkgconfig(SDL2_mixer)
BuildRequires: pkgconfig(SDL2_ttf)
BuildRequires: pkgconfig(zlib)
BuildRequires: liblzma-devel
BuildRequires: tbb-devel
BuildRequires: libfuzzylite-devel >= 6.0
BuildRequires: libluajit-devel
BuildRequires: libsquish-devel
#BuildRequires: libonnxruntime-devel
BuildRequires: qt6-tools-devel
#BuildRequires: git-core

Requires: ffmpeg

Summary(ru_RU.UTF-8): Open-source движок для игры HMM3:WoG

%description
The purpose of VCMI project is to rewrite entire HOMM 3: WoG engine from
scratch, giving it new and extended possibilities. We hope to support
mods and new towns already made by fans but abandoned because of game
code limitations.

VCMI is fan-made open-source project in progress. We already allow
support for maps of any sizes, higher resolutions and extended engine
limits. However, although working, the game is not finished. There are
still many features and functionalities to add, both old and brand new.

As yet VCMI is not standalone program, it uses Wake of Gods files and
graphics. You need to install WoG before running VCMI.

%description -l ru_RU.UTF8
Цель проекта VCMI состоит в том, чтобы переписать полностью движок
HoMM 3: WoG и тем самым дать ему новые и расширенные возможности.
Мы надеемся реализовать поддержку модов и новых городов, которые уже
сделаны фанатами, но от которых отказались из-за ограничений кода игры.

VCMI - это фанатский проект с открытым исходным кодом. Мы уже реализовали
поддержку карт любых размеров, более высокое разрешение и расширенные
возможности движка. Тем не менее, хотя игра и работает, она ещё не
закончена. Есть еще много особенностей, которые нужно добавить, как
старых, так и новых.

Пока VCMI не отдельная программа, она использует файлы от Wake of Gods.
Вам нужно установить WoG перед запуском VCMI.

%prep
%setup -a1
%patch -p1

rmdir launcher/lib/innoextract
mv innoextract launcher/lib/

%ifarch %e2k
# error: multiple definition of `typeinfo for
# TeamState::serialize<BinaryDeserializer>(BinaryDeserializer&)::Helper*'
%patch2000 -p1
%endif

%build
%cmake \
	-DCMAKE_SKIP_INSTALL_RPATH:BOOL=no \
	-DCMAKE_BUILD_TYPE=RelWithDebInfo \
	-DLIB_DIR=%_lib/%name \
	-DCMAKE_INSTALL_RPATH_USE_LINK_PATH=ON \
	-DENABLE_TEST=OFF \
	-DFORCE_BUNDLED_FL=OFF \
	-DENABLE_INNOEXTRACT=ON \
	-DENABLE_GOLDMASTER=ON \
	-DENABLE_DISCORD=OFF \
	-DENABLE_MMAI=OFF

%cmake_build

%install
%cmake_install

rm -f %buildroot%_libdir/*.a

%files
%doc docs/*
%_bindir/vcmibuilder
%_bindir/vcmiclient
%_bindir/vcmieditor
%_bindir/vcmilauncher
%_bindir/vcmiserver
%_datadir/%name/
%_datadir/metainfo/eu.vcmi.VCMI.metainfo.xml
%_desktopdir/*.desktop
%_iconsdir/hicolor/*/apps/*.png
%_iconsdir/hicolor/scalable/apps/*.svg
%_libdir/%name/

%changelog
* Sun Dec 27 2026 Anton Midyukov <antohami@altlinux.org> 1.8.0-alt1
- New version 1.8.0.

* Sat Aug 15 2026 Anton Midyukov <antohami@altlinux.org> 1.7.5-alt1
- New version 1.7.5.

* Tue Jul 28 2026 Anton Midyukov <antohami@altlinux.org> 1.7.4-alt2
- Rebuild without libonnxruntime.

* Thu May 21 2026 Anton Midyukov <antohami@altlinux.org> 1.7.4-alt1
- New version 1.7.4.

* Sun Mar 15 2026 Anton Midyukov <antohami@altlinux.org> 1.7.3-alt1
- New version 1.7.3.

* Sat Feb 14 2026 Anton Midyukov <antohami@altlinux.org> 1.7.2-alt1
- New version 1.7.2.

* Sat Jan 31 2026 Anton Midyukov <antohami@altlinux.org> 1.7.1-alt2
- Enable innoextract support.
- Update URL, add VCS.

* Wed Dec 31 2025 Anton Midyukov <antohami@altlinux.org> 1.7.1-alt1
- New version 1.7.1.

* Tue Dec 30 2025 Anton Midyukov <antohami@altlinux.org> 1.6.8-alt3
- Rebuild without libpostproc-devel (fix FTBFS.

* Tue Dec 02 2025 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 1.6.8-alt2
- e2k build fix

* Sun May 25 2025 Anton Midyukov <antohami@altlinux.org> 1.6.8-alt1
- New version 1.6.8.

* Sat Mar 01 2025 Anton Midyukov <antohami@altlinux.org> 1.6.7-alt1
- New version 1.6.7.

* Fri Feb 21 2025 Anton Midyukov <antohami@altlinux.org> 1.6.6-alt1
- New version 1.6.6.

* Sun Feb 02 2025 Anton Midyukov <antohami@altlinux.org> 1.6.4-alt1
- New version 1.6.4.

* Sun Jan 12 2025 Anton Midyukov <antohami@altlinux.org> 1.6.3-alt1
- New version 1.6.3.

* Mon Jan 06 2025 Anton Midyukov <antohami@altlinux.org> 1.6.2-alt1
- New version 1.6.2.

* Sun Dec 22 2024 Anton Midyukov <antohami@altlinux.org> 1.6.0-alt1
- New version 1.6.0.

* Sat Oct 19 2024 Anton Midyukov <antohami@altlinux.org> 1.5.7-alt2
- Fix build with boost 1.86
- build with qt6

* Thu Aug 29 2024 Anton Midyukov <antohami@altlinux.org> 1.5.7-alt1
- New version 1.5.7

* Sat Aug 10 2024 Anton Midyukov <antohami@altlinux.org> 1.5.6-alt1
- New version 1.5.6

* Sun Jul 28 2024 Anton Midyukov <antohami@altlinux.org> 1.5.5-alt1
- New version 1.5.5

* Mon Jul 15 2024 Anton Midyukov <antohami@altlinux.org> 1.5.4-alt1
- New version 1.5.4

* Sun Jun 02 2024 Anton Midyukov <antohami@altlinux.org> 1.5.2-alt1
- New version 1.5.2

* Sat May 11 2024 Anton Midyukov <antohami@altlinux.org> 1.5.0-alt1
- New version 1.5.0

* Wed Feb 07 2024 Anton Midyukov <antohami@altlinux.org> 1.4.5-alt1
- New version 1.4.5.

* Sat Jan 20 2024 Anton Midyukov <antohami@altlinux.org> 1.4.4-alt1
- New version 1.4.4.

* Fri Dec 08 2023 Anton Midyukov <antohami@altlinux.org> 1.4.0-alt1
- New version 1.4.0.

* Sat Sep 16 2023 Anton Midyukov <antohami@altlinux.org> 1.3.2-alt1
- new version

* Sat Sep 09 2023 Anton Midyukov <antohami@altlinux.org> 1.3.1-alt2
- update BR for build with ffmpeg-6.0

* Sat Aug 19 2023 Anton Midyukov <antohami@altlinux.org> 1.3.1-alt1
- new version 1.3.1

* Sat Aug 05 2023 Anton Midyukov <antohami@altlinux.org> 1.3.0-alt1
- new version 1.3.0

* Sun Apr 30 2023 Anton Midyukov <antohami@altlinux.org> 1.2.1-alt1
- new version 1.2.1

* Sat Apr 15 2023 Anton Midyukov <antohami@altlinux.org> 1.2.0-alt1
- new version 1.2.0

* Sat Dec 24 2022 Anton Midyukov <antohami@altlinux.org> 1.1.0-alt1
- new version 1.1.0

* Fri Sep 16 2022 Anton Midyukov <antohami@altlinux.org> 1.0.0-alt1
- new version 1.0.0
- build with system fuzzylite
- build with luajit
- ExclusiveArch: %%luajit_arches

* Wed Jul 29 2020 Anton Midyukov <antohami@altlinux.org> 0.99-alt6.20200705
- New snapshot

* Thu Jun 25 2020 Michael Shigorin <mike@altlinux.org> 0.99-alt5.1
- Spec fixup/cleanup
- E2K: avoid lcc-unsupported option

* Wed Dec 04 2019 Aleksei Nikiforov <darktemplar@altlinux.org> 0.99-alt5
- Rebuilt with boost-1.71.0.

* Fri Jun 22 2018 Anton Midyukov <antohami@altlinux.org> 0.99-alt4
- Rebuilt with ffmpeg 4.0

* Thu May 31 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 0.99-alt3.1
- NMU: rebuilt with boost-1.67.0

* Tue May 01 2018 Anton Midyukov <antohami@altlinux.org> 0.99-alt3
- Rebuilt with boost 1.66
- Update buildrequires

* Wed Jun 07 2017 Anton Midyukov <antohami@altlinux.org> 0.99-alt2
- Rebuild with ffmpeg.

* Wed Nov 02 2016 Anton Midyukov <antohami@altlinux.org> 0.99-alt1
- New version 0.99

* Thu Mar 03 2016 Anton Midyukov <antohami@altlinux.org> 0.98h-alt1
- New version.

* Sun Aug 23 2015 Anton Midyukov <antohami@altlinux.org> 0.98-alt1
- New version (Closes: 31364);
- Fix build with boost-1.58.

* Fri Oct 11 2013 Igor Zubkov <icesik@altlinux.org> 0.94-alt3
- rebuild with -O3 optimization

* Thu Oct 10 2013 Igor Zubkov <icesik@altlinux.org> 0.94-alt2
- rebuild with gcc 4.7

* Tue Oct 08 2013 Igor Zubkov <icesik@altlinux.org> 0.94-alt1
- 0.93 -> 0.94

* Sat Jun 22 2013 Igor Zubkov <icesik@altlinux.org> 0.93-alt1
- build for Sisyphus (closes #28586)

* Sun Oct 21 2012 VCMI - 0.9-2
- Second release of 0.9, Fixed battles crash

* Sat Oct 06 2012 VCMI - 0.9-1
- New upstream release

* Sun Jun 08 2012 VCMI - 0.89-1
- Initial version
