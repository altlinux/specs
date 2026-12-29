Name: patool
Version: 5.0.0
Release: alt1

Summary: Portable command line archive file manager

Packager: Vitaly Lipatov <lav@altlinux.ru>

License: GPLv3+
Group: Archiving/Other
Url: https://github.com/wummel/patool/

# Source-url: %__pypi_url %name
Source: %name-%version.tar

BuildArch: noarch
BuildRequires(pre): rpm-build-python3 rpm-build-intro
BuildRequires: python3-module-setuptools python3-module-setuptools-reproducible python3-module-wheel

%description
Various archive types can be created, extracted, tested and listed by
patool. The advantage of patool is its simplicity in handling archive
files without having to remember a myriad of programs and options.

The archive format is determined by the file(1) program and as a
fallback by the archive file extension.

patool supports 7z (.7z), ACE (.ace), ADF (.adf), ALZIP (.alz),
APE (.ape), AR (.a), ARC (.arc),
ARJ (.arj), BZIP2 (.bz2), CAB (.cab), COMPRESS (.Z), CPIO (.cpio),
DEB (.deb), DMS (.dms), FLAC (.flac), GZIP (.gz),
LRZIP (.lrz), LZH (.lha, .lzh), LZIP (.lz), LZMA (.lzma),
LZOP (.lzo), RPM (.rpm), RAR (.rar), RZIP (.rz), SHN (.shn), TAR (.tar),
XZ (.xz), ZIP (.zip, .jar) and ZOO (.zoo) formats. It relies on helper
applications to handle those archive formats (for example bzip2 for
BZIP2 archives).

The archive formats TAR, ZIP, BZIP2 and GZIP are supported natively
and do not require helper applications to be installed.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%_bindir/%name
#_man1dir/%name.*
%python3_sitelibdir/*

%changelog
* Mon Dec 28 2026 Vitaly Lipatov <lav@altlinux.ru> 5.0.0-alt1
- new version 5.0.0
- fixes:
  + CVE-2026-124584, GHSA-p24m-wf3f-3mf5: skip symlinks on gzip extraction

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 4.1.0-alt1
- new version 4.1.0

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 4.0.5-alt1
- new version 4.0.5

* Sat Mar 07 2026 Vitaly Lipatov <lav@altlinux.ru> 4.0.4-alt1
- new version 4.0.4

* Sun Mar 03 2024 Vitaly Lipatov <lav@altlinux.ru> 2.2.0-alt1
- new version 2.2.0 (with rpmrb script)

* Sun Feb 18 2024 Vitaly Lipatov <lav@altlinux.ru> 2.1.1-alt1
- new version 2.1.1 (with rpmrb script)

* Sat Oct 28 2023 Vitaly Lipatov <lav@altlinux.ru> 1.15.0-alt1
- new version 1.15.0
- switch to pyproject_build

* Tue Jan 21 2020 Vitaly Lipatov <lav@altlinux.ru> 1.12-alt2
- rebuild with python3

* Wed May 25 2016 Vitaly Lipatov <lav@altlinux.ru> 1.12-alt1
- new version 1.12 (with rpmrb script)

* Mon Dec 07 2015 Vitaly Lipatov <lav@altlinux.ru> 1.9-alt1
- new version 1.9 (with rpmrb script)

* Tue Jul 21 2015 Vitaly Lipatov <lav@altlinux.ru> 1.8-alt2
- fix zpaq commands according to the newest zpaq version

* Sun Jul 19 2015 Vitaly Lipatov <lav@altlinux.ru> 1.8-alt1
- new version 1.8 (with rpmrb script)

* Sat Jul 18 2015 Vitaly Lipatov <lav@altlinux.ru> 1.7-alt2
- add support zpaq files from future 1.8 version

* Sun Sep 14 2014 Vitaly Lipatov <lav@altlinux.ru> 1.7-alt1
- new version 1.7 (with rpmrb script)

* Mon May 05 2014 Vitaly Lipatov <lav@altlinux.ru> 1.5-alt1
- new version 1.5 (with rpmrb script)

* Tue Sep 03 2013 Vitaly Lipatov <lav@altlinux.ru> 1.4-alt1
- new version 1.4 (with rpmrb script)

* Fri Jul 26 2013 Vitaly Lipatov <lav@altlinux.ru> 1.2-alt1
- new version (1.2) with rpmgs script

* Thu Jun 13 2013 Vitaly Lipatov <lav@altlinux.ru> 1.1-alt1
- initial build for ALT Linux Sisyphus

* Wed Mar 16 2011 Stéphane Téletchéa <steletch@mandriva.org> 0.13-1mdv2011.0
+ Revision: 645373
- update to new version 0.13

* Sat Nov 06 2010 Jani Välimaa <wally@mandriva.org> 0.11-1mdv2011.0
+ Revision: 594246
- new version 0.11
- install files to a correct location
- fix license and clean spec

* Fri Aug 13 2010 Shlomi Fish <shlomif@mandriva.org> 0.10-2mdv2011.0
+ Revision: 569471
- Add missing BuildRequires (thanks to Anssi)
- Change to a more apprporiate group
- Correct some rpm errors - no Vendor
- Changed to the Mandriva release
- import patool


