%define geany_ver 2.1

Name: geany-plugins
Version: 2.1
Release: alt1.1

Summary: Plugins for Geany
License: GPLv2
Group: Development/Tools
Url: http://plugins.geany.org/

Packager: Fr. Br. George <george@altlinux.org>

Source: %name-%version.tar.bz2

BuildRequires: cppcheck geany-devel libcheck-devel
BuildRequires: libctpl-devel libgit2-devel
BuildRequires: libgpgme-devel libgtkspell3-devel libvte3-devel
BuildRequires: libwebkit2gtk4.1-devel libxml2-devel python3-dev
BuildRequires: pkgconfig(jsonrpc-glib-1.0)
BuildRequires: liblua5.1-devel /usr/bin/rst2html

%description
This is Geany plugin collection.

%prep
%setup
%autopatch -p1
sed -i '/^geanyluadir/s@.*@geanyluadir = %_libdir/geany@' geanylua/Makefile.am

%build
%add_optflags %(getconf LFS_CFLAGS)
%autoreconf
%configure
%make_build

%install
%makeinstall_std --silent --no-print-directory
%find_lang %name

%files -f %name.lang
%doc %_defaultdocdir/%name
%_libdir/geany/*.so
%_libdir/lib*
%_datadir/%name/*

%exclude %_libdir/geany/*.la

%changelog
* Wed Dec 23 2026 Yuri N. Sedunov <aris@altlinux.org> 2.1-alt1.1
- rebuilt with libwebkit2gtk-4.1
- removed useless separate -vc & -common subpackages
- updated BR
- some spec cleanups

* Sat Jun 13 2026 Alexey Appolonov <alexey@altlinux.org> 2.1-alt1
- New version 2.1.

* Wed Feb 12 2025 Ivan A. Melnikov <iv@altlinux.org> 2.0-alt2
- Apply changes from upstream PR 1315 to fix FTBFS.

* Wed Oct 25 2023 Fr. Br. George <george@altlinux.org> 2.0-alt1
- Autobuild version bump to 2.0

* Sun Apr 02 2023 Yuri N. Sedunov <aris@altlinux.org> 1.38-alt2
- cherry-picked "Simplify libgit2 version checks" (668f5d0) and
  "Add support for libgit2 1.4" (5d9f1bc),
  rebuilt with libgit2-1.6.3

* Mon May 23 2022 Fr. Br. George <george@altlinux.ru> 1.38-alt1
- Autobuild version bump to 1.38

* Fri May 07 2021 Fr. Br. George <george@altlinux.ru> 1.37-alt2
- Build with geany-1.37.1

* Sat Nov 07 2020 Fr. Br. George <george@altlinux.ru> 1.37-alt1
- Autobuild version bump to 1.37
- Switch to GTK3

* Wed Jun 24 2020 Michael Shigorin <mike@altlinux.org> 1.36-alt2
- Fix ftbfs (specify python version explicitly)

* Mon Nov 04 2019 Fr. Br. George <george@altlinux.ru> 1.36-alt1
- Autobuild version bump to 1.36

* Wed May 22 2019 Fr. Br. George <george@altlinux.ru> 1.35-alt1
- Autobuild version bump to 1.35

* Wed Feb 27 2019 Fr. Br. George <george@altlinux.ru> 1.34.1-alt0.1
- Autobuild version bump to 1.34
- Build with Geany 1.34.1

* Mon Mar 19 2018 Fr. Br. George <george@altlinux.ru> 1.33-alt1
- Autobuild version bump to 1.33

* Tue Sep 26 2017 Fr. Br. George <george@altlinux.ru> 1.31-alt2
- Rebuild with new libgit2

* Fri Aug 25 2017 Fr. Br. George <george@altlinux.ru> 1.31-alt1
- Autobuild version bump to 1.31

* Fri Mar 24 2017 Yuri N. Sedunov <aris@altlinux.org> 1.30-alt1.1
- rebuilt against libgit2.so.25

* Mon Mar 13 2017 Fr. Br. George <george@altlinux.ru> 1.30-alt1
- Autobuild version bump to 1.30

* Tue Feb 07 2017 Igor Vlasenko <viy@altlinux.ru> 1.28-alt1.1
- NMU: rebuild with new lua

* Thu Jul 14 2016 Fr. Br. George <george@altlinux.ru> 1.28-alt1
- Autobuild version bump to 1.28

* Tue Jul 05 2016 Fr. Br. George <george@altlinux.ru> 1.27-alt1
- Autobuild version bump to 1.27
- Build additional modules

* Mon May 12 2014 Fr. Br. George <george@altlinux.ru> 1.24-alt1
- Autobuild version bump to 1.24

* Thu May 23 2013 Fr. Br. George <george@altlinux.ru> 1.23-alt2
- Rebuild with geany 1.23.1

* Mon Apr 01 2013 Fr. Br. George <george@altlinux.ru> 1.23-alt1
- Autobuild version bump to 1.23
- GDB and noarch plugins vanished

* Thu Jul 26 2012 Fr. Br. George <george@altlinux.ru> 1.22-alt1
- Autobuild version bump to 1.22
- Update BuildRequires for more plugins to build

* Thu May 24 2012 Fr. Br. George <george@altlinux.ru> 0.21.1-alt2
- Remove release dependency

* Tue Jan 10 2012 Fr. Br. George <george@altlinux.ru> 0.21.1-alt1
- Autobuild version bump to 0.21.1

* Fri Jan 14 2011 Fr. Br. George <george@altlinux.ru> 0.20-alt1
- Autobuild version bump to 0.20
- Add unpackaged files

* Sun Jan 09 2011 Mykola Grechukh <gns@altlinux.ru> 0.19-alt4
- trying to fix build

* Sun Jan 09 2011 Mykola Grechukh <gns@altlinux.ru> 0.19-alt3
- split by plugins

* Sun Jan 09 2011 Mykola Grechukh <gns@altlinux.ru> 0.19-alt2
- first build for ALT Linux
