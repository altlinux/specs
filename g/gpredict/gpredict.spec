%define appid dk.oz9aec.Gpredict

%define _localstatedir %_var
Name: gpredict
Version: 2.7
Release: alt1
Summary: Real-time satellite tracking and orbit prediction program
Group: Communications
License: GPL-2.0-or-later
URL: https://oz9aec.dk/gpredict/
VCS: https://github.com/csete/gpredict

Source: %name-%version.tar

BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(goocanvas-2.0)
BuildRequires: libcurl-devel
BuildRequires: desktop-file-utils
BuildRequires: intltool >= 0.21
BuildRequires: %_bindir/desktop-file-install

%description
Gpredict is a real time satellite tracking and orbit prediction
program written using the Gtk+ widgets. Gpredict is targeted mainly
towards ham radio operators but others interested in satellite
tracking may find it useful as well. Gpredict uses the SGP4/SDP4
algorithms, which are compatible with the NORAD Keplerian elements.

%prep
%setup

echo %version > .tarball-version

%build
%autoreconf
%configure
%make_build

%install
%makeinstall_std
%find_lang %name

%files -f %name.lang
%doc AUTHORS COPYING ChangeLog NEWS README
%_bindir/%name
%_datadir/metainfo/%appid.metainfo.xml
%_datadir/%name
%_desktopdir/*%name.desktop
%_pixmapsdir/gpredict
%_iconsdir/hicolor/scalable/apps/gpredict.svg
%_man1dir/gpredict.1.*

%changelog
* Wed Dec 30 2026 Anton Midyukov <antohami@altlinux.org> 2.7-alt1
- New version 2.7.

* Tue Jun 09 2026 Anton Midyukov <antohami@altlinux.org> 2.4-alt1
- New version 2.5.1.

* Thu Dec 10 2020 Anton Midyukov <antohami@altlinux.org> 2.2.1-alt2
- Fix build with gcc10
- Add appdata metafile

* Wed Mar 28 2018 Anton Midyukov <antohami@altlinux.org> 2.2.1-alt1
- New version 2.2.1

* Sun Sep 03 2017 Anton Midyukov <antohami@altlinux.org> 1.3-alt1.20170617.1
- Initial build for ALT Sisyphus.
