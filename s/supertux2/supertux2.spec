Name: supertux2
Version: 0.7.0.1
Release: alt1

Summary: Classic 2D jump'n run sidescroller game in a Super Mario style
License: GPL-3.0-or-later AND CC-BY-SA-3.0 AND GPL-2.0-or-later AND GPL-1.0-only
Group: Games/Arcade

URL: https://www.supertux.org/
VCS: https://github.com/SuperTux/supertux

# Source-url: https://github.com/SuperTux/supertux/releases/download/v%version/SuperTux-v%version-Source.tar.gz
Source: SuperTux-v%version-Source.tar

Source1: supertux-16x16.png
Source2: supertux-32x32.png
Source3: supertux-48x48.png

Requires: %name-data = %EVR

BuildPreReq: cmake rpm-macros-cmake rpm-build-ninja doxygen
BuildRequires: gcc-c++
BuildRequires: pkgconfig(libpng)
BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(physfs)
BuildRequires: libglm-devel
BuildRequires: libfreetype-devel
BuildRequires: pkgconfig(sdl2)
BuildRequires: libSDL2_image-devel
BuildRequires: libSDL2_ttf-devel
BuildRequires: pkgconfig(openal)
BuildRequires: pkgconfig(ogg)
BuildRequires: pkgconfig(vorbis)
BuildRequires: pkgconfig(glew)
BuildRequires: libcurl-devel
BuildRequires: pkgconfig(fmt)

%description
SuperTux is a jump'n run like game, with strong inspiration from the
Super Mario Bros games for Nintendo.

Run and jump through multiple worlds, fighting off enemies by jumping
on them or bumping them from below.  Grabbing power-ups and other stuff
on the way.

Note! This is a still development version.

%package data
Summary: Data files for supertux2
Group: Games/Arcade
BuildArch: noarch
Requires: %name = %EVR

%description data
SuperTux is a jump'n run like game, with strong inspiration from the
Super Mario Bros games for Nintendo.

Run and jump through multiple worlds, fighting off enemies by jumping
on them or bumping them from below. Grabbing power-ups and other stuff
on the way.

This is package contains data files for supertux2.

%prep
%setup -n SuperTux-v%version-Source
%autopatch -p1

%ifarch %e2k
# see also https://github.com/albertodemichelis/squirrel/pull/226/commits
# (thx Ramil Sattarov for the reference)
sed -i 's/LINKER_LANGUAGE C/&XX/' external/squirrel/sq/CMakeLists.txt
%endif

%build
%cmake \
        -GNinja \
        -DINSTALL_SUBDIR_BIN=bin \
        -DINSTALL_SUBDIR_SHARE=share/supertux2 \
        -DCMAKE_BUILD_TYPE="RelWithDebInfo" \
        -DENABLE_BOOST_STATIC_LIBS=OFF \
        -DUSE_STATIC_SIMPLESQUIRREL=ON

%cmake_build 

%install
%cmake_install
%find_lang %name

install -pDm644 %SOURCE1 %buildroot/%_miconsdir/%name.png
install -pDm644 %SOURCE2 %buildroot/%_niconsdir/%name.png
install -pDm644 %SOURCE3 %buildroot/%_liconsdir/%name.png

# install game man file
install -pDm644 man/man6/%name.6 %buildroot/%_man6dir/%name.6

rm -rf %buildroot/%_docdir/supertux2/

%files -f %name.lang
%_bindir/supertux2
%_desktopdir/supertux2.desktop
%doc LICENSE.txt NEWS.md README.md

%files data
%_datadir/supertux2
%_datadir/metainfo/*
%_miconsdir/*.png
%_niconsdir/*.png
%_liconsdir/*.png
%dir %_iconsdir/hicolor/scalable
%dir %_iconsdir/hicolor/scalable/apps
%_iconsdir/hicolor/scalable/apps/*
%exclude %_pixmapsdir/supertux.*
%_man6dir/*
%exclude %_datadir/supertux2/sounds/normalize.sh

%changelog
* Thu Dec 03 2026 Leontiy Volodin <lvol@altlinux.org> 0.7.0.1-alt1
- New version 0.7.0.1.

* Sun Mar 22 2026 Anton Midyukov <antohami@altlinux.org> 0.7.0-alt1
- New version 0.7.0.
- supertux2-data: add runtime dependency on supertux2.

* Thu Apr 17 2025 Leontiy Volodin <lvol@altlinux.org> 0.6.3-alt3
- Fixed build with cmake 4.

* Thu Jun 02 2022 Leontiy Volodin <lvol@altlinux.org> 0.6.3-alt2
- Fixed build with gcc12.

* Mon Dec 27 2021 Leontiy Volodin <lvol@altlinux.org> 0.6.3-alt1
- New version (0.6.3) with rpmgs script.
- Built with ninja instead make.

* Tue Feb 02 2021 Leontiy Volodin <lvol@altlinux.org> 0.6.2-alt3
- Fixed sisyphus_check error.

* Fri Jan 08 2021 Michael Shigorin <mike@altlinux.org> 0.6.2-alt2
- E2K: ftbfs fixup (patch by Georgy Shepelev, thx Ramil Sattarov)
- Minor spec cleanup

* Mon May 18 2020 Leontiy Volodin <lvol@altlinux.org> 0.6.2-alt1
- New version (0.6.2) with rpmgs script.

* Mon Dec 16 2019 Leontiy Volodin <lvol@altlinux.org> 0.6.1-alt1
- New version (0.6.1) with rpmgs script.
- Updated License in spec.

* Tue Dec 25 2018 Leontiy Volodin <lvol@altlinux.org> 0.6.0-alt2.1
- Fixed Russian translations in settings

* Mon Dec 24 2018 Leontiy Volodin <lvol@altlinux.org> 0.6.0-alt2
- 0.6.0 final release

* Mon Dec 17 2018 Leontiy Volodin <lvol@altlinux.org> 0.6.0-alt1.rc1
- 0.6.0 pre-release (rc1)

* Thu Dec 06 2018 Leontiy Volodin <lvol@altlinux.org> 0.6.0-alt1.beta1
- 0.6.0 pre-release (beta1)
- Fixed post-install files
 
* Wed Nov 21 2018 Leontiy Volodin <lvol@altlinux.org> 0.6.0-alt1.alpha3
- 0.6.0 pre-release (alpha3)
- fixed build
- changed url
- new list build deps because change upstream build process
- remove patch (the same in mainstream now)
- changed %%files

* Thu May 31 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 0.5.1-alt3.1
- NMU: rebuilt with boost-1.67.0

* Fri Apr 27 2018 Anton Midyukov <antohami@altlinux.org> 0.5.1-alt3
- rebuilt with boost 1.66

* Wed Aug 30 2017 Anton Midyukov <antohami@altlinux.org> 0.5.1-alt2
- rebuilt with boost-1.65.0

* Sat Dec 10 2016 Anton Midyukov <antohami@altlinux.org> 0.5.1-alt1
- 0.5.1 release

* Wed Oct 19 2016 Anton Midyukov <antohami@altlinux.org> 0.5.0-alt2
- remove conflict with supertux

* Mon Sep 26 2016 Anton Midyukov <antohami@altlinux.org> 0.5.0-alt1
- 0.5.0 release

* Thu Jul 07 2016 Anton Midyukov <antohami@altlinux.org> 0.4.0-alt1
- 0.4.0 release

* Mon Apr 11 2016 Gleb F-Malinovskiy (qa) <qa_glebfm at altlinux.org> 0.3.4-alt6.qa1
- Rebuilt for gcc5 C++11 ABI.

* Mon Jul 29 2013 Igor Zubkov <icesik@altlinux.org> 0.3.4-alt6
- 0.3.4 release

* Sun Jul 21 2013 Igor Zubkov <icesik@altlinux.org> 0.3.4-alt5
- git snapshot from f9e48410db28cb4bd1b91fa46414be660d3f5f8b

* Sat Jul 06 2013 Igor Zubkov <icesik@altlinux.org> 0.3.4-alt4
- git snapshot from cabf498f3931ad06fc696ddee840778240fbf130

* Sat Jun 22 2013 Igor Zubkov <icesik@altlinux.org> 0.3.4-alt3
- fix Summary
- git snapshot from 0fdd44fa8c98960abcd6a956c85ba362e45df39e

* Wed Jan 30 2013 Igor Zubkov <icesik@altlinux.org> 0.3.4-alt2
- git snapshot from 60478aa53db0d2874acc495037ff4f94b2efc3ae
- %%exclude %%_datadir/supertux2/sounds/normalize.sh

* Mon Oct 01 2012 Igor Zubkov <icesik@altlinux.org> 0.3.4-alt1
- git snapshot from c7cab5080d6aef977159766cbd8cbdc6b68b38eb
- relocate data from /usr/share/games/ to /usr/share/
- buildreq

* Sun Jul 22 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.3.3-alt3.1
- Fixed build

* Thu Apr 12 2012 Igor Zubkov <icesik@altlinux.org> 0.3.3-alt3
- Build with libcurl for addons manager

* Wed Apr 11 2012 Igor Zubkov <icesik@altlinux.org> 0.3.3-alt2
- Rebuilt for debuginfo
- buildreq

* Sat Nov 27 2010 Anton Chernyshov <ach@altlinux.org> 0.3.3-alt1
- upstream 0.3.3 release
- completely new list build deps because change upstream build process
- fix macros in spec

* Sun Oct 25 2009 Igor Vlasenko <viy@altlinux.ru> 0.3.1d-alt4.1
- a friendly repocop NMU: fixed _niconsdir.

* Tue Aug 04 2009 Igor Zubkov <icesik@altlinux.org> 0.3.1d-alt4
- fix FTBFS

* Wed Dec 03 2008 Igor Zubkov <icesik@altlinux.org> 0.3.1d-alt3
- fix requires

* Tue Dec 02 2008 Igor Zubkov <icesik@altlinux.org> 0.3.1d-alt2
- apply patch from repocop
- fix desktop file
- move data files to noarch subpackage
- buildreq

* Mon Oct 06 2008 Ilya Mashkin <oddity@altlinux.ru> 0.3.1d-alt1.1
- rebuild

* Mon Mar 10 2008 Igor Zubkov <icesik@altlinux.org> 0.3.1d-alt1
- 0.3.0 -> 0.3.1d

* Sat Feb 17 2007 Igor Zubkov <icesik@altlinux.org> 0.3.0-alt1
- 0.1.3 -> 0.3.0 (closes #10563)
- warning: this is Tech Demo release
- buildreq
- rename supertux to supertux2
- add Conflict to supertux

* Fri May 19 2006 Eugene V. Horohorin <genix@altlinux.ru> 0.1.3-alt2
- gcc4.1 compatible
- menu-file removed (using desktop-file instead)

* Sun Jul 24 2005 Eugene V. Horohorin <genix@altlinux.ru> 0.1.3-alt1
- 0.1.3

* Tue Oct 26 2004 Eugene V. Horohorin <genix@altlinux.ru> 0.1.2-alt2
- menu file group fix

* Thu Aug 26 2004 Eugene V. Horohorin <genix@altlinux.ru> 0.1.2-alt1
- new version

* Tue Jul 06 2004 Anton Farygin <rider@altlinux.ru> 0.1.1-alt1
- new version
- menu permissions fixed (#4169)

* Sun May 16 2004 Albert R. Valiev <darkstar@altlinux.ru> 0.1.0-alt2
- Fixed menu file

* Wed May 05 2004 Albert R. Valiev <darkstar@altlinux.ru> 0.1.0-alt1
- Initial release
