%define _name dejavu-fonts-ttf
%define fname dejavu

Name: fonts-ttf-%fname
Version: 2.37
Release: alt4

Summary: A font family based on the Bitstream Vera Fonts with a wider set of characters
License: Freely distributable
Group: System/Fonts/True type

Url: http://dejavu.sourceforge.net
Source0: http://downloads.sourceforge.net/%fname/dejavu-fonts-ttf-%{version}.tar.bz2
Source100: dejavu-fonts-ttf.watch
Packager: Alexey Rusakov <ktirf@altlinux.ru>

BuildArch: noarch
BuildPreReq: rpm-build-fonts >= 0.3
BuildRequires: fonttools
BuildRequires: xmlstarlet
PreReq: fontconfig >= 2.4.2

Obsoletes: %fname-fonts-ttf < 2.10
Provides: %fname-fonts-ttf = %version-%release
Provides: fonts-ttf-core

Summary(ru_RU.UTF-8): Шрифты, основанные на Bitstream Vera, с более широким набором символов 

%description
The DejaVu fonts are a font family based on the Bitstream Vera Fonts
release 1.10. Its purpose is to provide a wider range of characters
(see Current status page for more information) while maintaining the
original look and feel.

%description -l ru_RU.UTF-8
DejaVu - это набор шрифтов, основанных на Bitstream Vera release 1.10.
Цель проекта DejaVu - предоставить более широкий набор символов,
сохраняя при этом первоначальный облик шрифта.

%prep
%setup -n %_name-%version

%build
# Keep unencoded glyphs used by OpenType layout as well as Unicode-mapped glyphs.
for font in ttf/DejaVuSans{,Condensed}{,-Bold,-Oblique,-BoldOblique}.ttf; do
    ttx -q -t GlyphOrder -o glyphs.xml "$font"
    xmlstarlet sel -t -m '//GlyphID[not(
        @name="uni26A2" or @name="uni26A3" or @name="uni26A4" or @name="uni26A5" or
        @name="uni26A6" or @name="uni26A7" or @name="uni26A8")]' \
        -v @name -n glyphs.xml > keep-glyphs.txt
    pyftsubset "$font" --output-file="$font.subset" --glyphs-file=keep-glyphs.txt \
        --retain-gids --no-layout-closure --layout-features='*' --legacy-kern \
        --legacy-cmap --name-IDs='*' --name-languages='*' --name-legacy \
        --glyph-names --notdef-outline --passthrough-tables
    mv "$font.subset" "$font"
done

%install
pushd ttf
%ttf_fonts_install %fname
popd
mkdir -p %buildroot%_sysconfdir/fonts/conf.avail
install -m644 -pD fontconfig/{??-unhint-small-dejavu*.conf,??-dejavu*.conf} \
    %buildroot%_sysconfdir/fonts/conf.avail/

%files -f ttf/%fname.files
%_sysconfdir/fonts/conf.avail/*.conf
%doc AUTHORS BUGS LICENSE NEWS README* status.txt unicover.txt

%changelog
* Wed Dec 23 2026 Sergey Konev <darisishe@altlinux.org> 2.37-alt4
- NMU: Update the glyph subset for DejaVu Sans and DejaVu Sans Condensed.

* Fri Dec 04 2026 Grant Makyan <karonus@altlinux.org> 2.37-alt3
- Remove U+26A2, U+26A3, and U+26A7 from DejaVu Sans.

* Wed Dec 25 2019 Fr. Br. George <george@altlinux.ru> 2.37-alt2
- Rebuild for eliminating symlink

* Sun Jul 31 2016 Michael Shigorin <mike@altlinux.org> 2.37-alt1
- new version (watch file uupdate)

* Tue Jul 26 2016 Michael Shigorin <mike@altlinux.org> 2.36-alt1
- new version (watch file uupdate)

* Mon May 18 2015 Michael Shigorin <mike@altlinux.org> 2.35-alt1
- new version (watch file uupdate)

* Wed Jun 18 2014 Michael Shigorin <mike@altlinux.org> 2.34-alt1
- new version (watch file uupdate)
- minor spec cleanup

* Thu Jul 21 2011 Michael Shigorin <mike@altlinux.org> 2.33-alt1
- 2.33

* Tue Dec 22 2009 Alexey Rusakov <ktirf@altlinux.org> 2.30-alt2
- Provide fonts-ttf-core (Closes: ALT#22588).

* Fri Aug 28 2009 Alexey Rusakov <ktirf@altlinux.org> 2.30-alt1
- New version 2.30 (with rpmrb script).

* Mon Mar 09 2009 Alexey Rusakov <ktirf@altlinux.org> 2.29-alt1
- New version 2.29 (with rpmrb script).

* Mon Dec 22 2008 Alexey Rusakov <ktirf@altlinux.org> 2.28-alt1
- New version (2.28).
- Added Packager tag.
- Updated installation sequence due to updates in fontconfig files.

* Mon Sep 08 2008 Alexey Rusakov <ktirf@altlinux.org> 2.26-alt1
- New version (2.26).
- Fixed the License tag (closing ALT Bug 17052).

* Tue May 20 2008 Alexey Rusakov <ktirf@altlinux.org> 2.25-alt1
- New version (2.25).
- Fixed ALT Bug 15408 (no more forcing DejaVu as sans-serif).

* Tue Mar 11 2008 Alexey Rusakov <ktirf@altlinux.org> 2.24-alt1
- New version 2.24 (with rpmrb script).

* Sat Feb 02 2008 Alexey Rusakov <ktirf@altlinux.org> 2.23-alt2
- Fixed fontconfig files location (conf.avail instead of conf.d; only
  symlinks in conf.d).
- Use rpm-build-licenses.

* Sun Jan 20 2008 Alexey Rusakov <ktirf@altlinux.org> 2.23-alt1
- New version 2.23.
- Changed the tarball name and installation procedure according to upstream changes.

* Tue Oct 30 2007 Alexey Rusakov <ktirf@altlinux.org> 2.21-alt1
- new version 2.21 (with rpmrb script)

* Mon Sep 17 2007 Alexey Rusakov <ktirf@altlinux.org> 2.20-alt1
- new version (2.20)

* Fri Sep 07 2007 Alexey Rusakov <ktirf@altlinux.org> 2.19-alt2
- updated according to the new fonts policy

* Tue Aug 07 2007 Alexey Rusakov <ktirf@altlinux.org> 2.19-alt1
- new version 2.19 (with rpmrb script)
- updated the download link on SourceForge to be mirror-agnostic.

* Sun Jul 01 2007 Alexey Rusakov <ktirf@altlinux.org> 2.18-alt1
- new version 2.18 (with rpmrb script)

* Mon May 14 2007 Alexey Rusakov <ktirf@altlinux.org> 2.17-alt1
- new version 2.17 (with rpmrb script)

* Tue Apr 03 2007 Alexey Rusakov <ktirf@altlinux.org> 2.16-alt1
- new version 2.16 (with rpmrb script)

* Mon Feb 19 2007 Alexey Rusakov <ktirf@altlinux.org> 2.15-alt1
- new version 2.15 (with rpmrb script)

* Wed Jan 17 2007 Alexey Rusakov <ktirf@altlinux.org> 2.14-alt1
- new version (2.14)
- using macros from rpm-build-fonts. The specfile somehow squeezed.

* Tue Dec 19 2006 Alexey Rusakov <ktirf@altlinux.org> 2.13-alt1
- new version 2.13 (with rpmrb script)

* Sun Oct 22 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.11-alt1
- new version 2.11 (with rpmrb script)

* Mon Sep 18 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.10-alt1
- new version 2.10 (with rpmrb script)

* Sun Jul 16 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.8-alt1
- new version 2.8 (with rpmrb script)

* Sun Jun 18 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.7-alt1
- new version 2.7 (with rpmrb script)

* Tue May 16 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.6-alt1
- new version 2.6 (with rpmrb script)

* Mon May 15 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.6.0-alt1
- new version 2.6.0 (with rpmrb script)

* Sun Apr 16 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.5-alt1
- new version 2.5 (with rpmrb script)

* Sun Apr 16 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.5.0-alt1
- new version 2.5.0 (with rpmrb script)

* Tue Mar 21 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.4-alt1
- new version

* Tue Feb 21 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.3-alt1
- new version

* Mon Jan 16 2006 Alexey Rusakov <ktirf@altlinux.ru> 2.2-alt1
- new version

* Sat Nov 26 2005 Alexey Rusakov <ktirf@altlinux.ru> 2.0-alt2
- changes according to the draft of a font packages policy:
- - moved the fonts from .../fonts/default/TrueType-dejavu to .../fonts/ttf/dejavu.
- - renamed the package to fonts-ttf-dejavu.

* Sat Nov 12 2005 Alexey Rusakov <ktirf@altlinux.ru> 2.0-alt1
- new version

* Mon Oct 17 2005 Alexey Rusakov <ktirf@altlinux.ru> 1.15-alt1
- new version

* Sun Sep 18 2005 Alexey Rusakov <ktirf@altlinux.ru> 1.14-alt1
- New upstream version.

* Mon Aug 22 2005 Alexey Rusakov <ktirf@altlinux.ru> 1.13-alt2
- A quickfix for Mono fonts that were broken in original 1.13.

* Mon Aug 15 2005 Alexey Rusakov <ktirf@altlinux.ru> 1.13-alt1
- New upstream version.

* Wed Aug 03 2005 Alexey Rusakov <ktirf@altlinux.ru> 1.12-alt1
- New upstream version.

* Mon Jun 20 2005 Alexey Rusakov <ktirf@altlinux.ru> 1.11-alt1
- New upstream version.

* Tue May 24 2005 Alexey Rusakov <ktirf@altlinux.ru> 1.10-alt1
- New upstream version.

* Mon Apr 18 2005 Alexey Rusakov <ktirf@altlinux.ru> 1.9-alt1
- New upstream version.

* Fri Apr 01 2005 Alexey Rusakov <ktirf@altlinux.ru> 1.8-alt1
- Initial Sisyphus package.

