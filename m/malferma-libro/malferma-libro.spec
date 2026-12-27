%define _unpackaged_files_terminate_build 1
%define oname malferma_libro
%define longname io.github.malferma_libro.Reader

Name: malferma-libro
Version: 0.9.0
Release: alt1

Summary: Free and open-source desktop ebook reader
License: GPLv3+
Group: Office
URL: https://github.com/gagafes/malferma-libro
VCS: https://github.com/gagafes/malferma-libro

BuildRequires(pre): rpm-build-python3
BuildRequires(pre): rpm-build-gir
BuildRequires: python3-module-setuptools

BuildArch: noarch

Source: %name-%version.tar

%description
Free and open-source desktop ebook reader with a local
library and support for OPDS catalogs.

Formats - EPUB, MOBI (DRM-free), FB2, FB2.ZIP, TXT, PDF,
DjVu, HTML, XHTML, Markdown and CBZ.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

install -Dm 644 data/applications/%longname.desktop %buildroot%_desktopdir/%longname.desktop
for r in 16 22 24 32 48 64 96 128 256 512
do
 install -Dm 0644 data/icons/hicolor/${r}x${r}/apps/%longname.png %buildroot%_iconsdir/hicolor/${r}x${r}/apps/%longname.png
done
install -Dm 0644 data/icons/hicolor/scalable/apps/%longname.svg %buildroot%_iconsdir/hicolor/scalable/apps/%longname.svg
install -Dm 0644 data/metainfo/%longname.metainfo.xml %buildroot%_datadir/metainfo/%longname.metainfo.xml

%files
%doc *.md
%_bindir/%name
%_desktopdir/%longname.desktop
%_iconsdir/hicolor/*/*/%longname.*
%_datadir/metainfo/%longname.metainfo.xml
%python3_sitelibdir/%oname
%python3_sitelibdir/%{pyproject_distinfo %oname}

%changelog
* Mon Dec 28 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.9.0-alt1
- 0.8.0 -> 0.9.0

* Tue Dec 22 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.8.0-alt1
- First build.

